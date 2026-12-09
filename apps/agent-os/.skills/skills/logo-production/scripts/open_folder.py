"""Open registered LDL folders through the local ldl-folder:// handler."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[3]
DESKTOP_ID = 'logo-design-labs-folders.desktop'


def resolve_folder(uri, root=ROOT):
    url = urlsplit(uri)
    if url.scheme != 'ldl-folder' or url.netloc != 'open' or url.query or url.fragment:
        raise ValueError('Expected an LDL folder link.')
    parts = unquote(url.path).strip('/').split('/')
    if len(parts) not in (1, 2, 3) or not all(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9-]*', p) for p in parts):
        raise ValueError('Invalid project, concept or treatment identifier.')
    projects = (root / 'projects').resolve()
    project = (projects / parts[0]).resolve()
    if not project.is_relative_to(projects) or project == projects:
        raise ValueError('Project escapes the workspace.')
    brief = json.loads((project / 'brief.json').read_text())
    folder = project
    if len(parts) >= 2:
        cid = parts[1]
        concept = next((c for c in brief['concepts'] if c['id'] == cid), None)
        treatment = None
        if len(parts) == 3:
            treatment = next((t for t in (concept or {}).get('treatments', []) if t['id'] == parts[2]), None)
            if treatment is None:
                raise ValueError('Treatment is not registered in this concept.')
        elif concept is None:
            for candidate in brief['concepts']:
                treatment = next((t for t in candidate.get('treatments', []) if t.get('legacy_id') == cid), None)
                if treatment:
                    concept = candidate
                    break
        if concept is None:
            raise ValueError('Concept is not registered in this project.')
        concept_root = project / 'concepts'
        folder = concept_root / concept['id']
        if not folder.resolve().is_relative_to(concept_root):
            raise ValueError('Concept escapes its project.')
        if treatment:
            treatment_root = folder / 'treatments'
            folder = (treatment_root / treatment['id']).resolve()
            if not folder.is_relative_to(treatment_root.absolute()):
                raise ValueError('Treatment escapes its concept.')
        folder = folder.resolve()
    if not folder.is_dir():
        raise ValueError('Folder does not exist.')
    return folder


def desktop_quote(value):
    # Desktop Entry string escaping, followed by Exec argument escaping.
    value = str(value).replace('%', '%%').replace('\\', '\\\\')
    for char in ('"', '`', '$'):
        value = value.replace(char, '\\' + char)
    return '"' + value.replace('\\', '\\\\') + '"'


def open_in_file_manager(folder):
    # Reuse a running Dolphin window rather than starting a second GUI process.
    gdbus = shutil.which('gdbus')
    if gdbus and os.environ.get('DBUS_SESSION_BUS_ADDRESS'):
        base = [gdbus, '--session', '--dest', 'org.freedesktop.FileManager1']
        try:
            result = subprocess.run([gdbus, 'introspect', *base[1:], '--object-path', '/dolphin', '--xml'],
                                    check=True, capture_output=True, text=True, timeout=3)
            windows = ET.fromstring(result.stdout).findall('node')
            window = next(n.attrib['name'] for n in windows if re.fullmatch(r'Dolphin_\d+', n.attrib.get('name', '')))
            call = [gdbus, 'call', *base[1:], '--object-path', '/dolphin/' + window, '--method']
            subprocess.run([*call, 'org.kde.dolphin.MainWindow.openDirectories', json.dumps([folder.as_uri()]), 'false'],
                           check=True, capture_output=True, text=True, timeout=5)
            try:
                subprocess.run([*call, 'org.kde.dolphin.MainWindow.activateWindow', os.environ.get('XDG_ACTIVATION_TOKEN', '')],
                               capture_output=True, timeout=3)
            except (OSError, subprocess.SubprocessError):
                pass  # The folder is already open even if focus activation is denied.
            return
        except (OSError, subprocess.SubprocessError, ET.ParseError, StopIteration):
            pass
    opener = shutil.which('dolphin') or shutil.which('xdg-open')
    if not opener:
        raise ValueError('Dolphin or xdg-open is required.')
    subprocess.Popen([opener, str(folder)], stdin=subprocess.DEVNULL,
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)


def install():
    mime = 'x-scheme-handler/ldl-folder'
    existing = subprocess.run(['xdg-mime', 'query', 'default', mime], check=True, capture_output=True, text=True).stdout.strip()
    if existing and existing != DESKTOP_ID:
        raise ValueError('ldl-folder is already registered to another application: ' + existing)
    applications = Path(os.environ.get('XDG_DATA_HOME', Path.home() / '.local/share')) / 'applications'
    applications.mkdir(parents=True, exist_ok=True)
    desktop = applications / DESKTOP_ID
    desktop.write_text('[Desktop Entry]\nType=Application\nName=Logo Design Labs Folders\n'
                       'Comment=Open registered logo folders in Dolphin\nNoDisplay=true\nTerminal=false\n'
                       f'Exec={desktop_quote(sys.executable)} {desktop_quote(Path(__file__).resolve())} %u\n'
                       f'MimeType={mime};\n')
    if shutil.which('desktop-file-validate'):
        subprocess.run(['desktop-file-validate', str(desktop)], check=True)
    if shutil.which('update-desktop-database'):
        subprocess.run(['update-desktop-database', str(applications)], check=True)
    subprocess.run(['xdg-mime', 'default', DESKTOP_ID, mime], check=True)
    print('Installed LDL folder handler: ' + str(desktop))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('uri', nargs='?')
    parser.add_argument('--install', action='store_true')
    parser.add_argument('--resolve', action='store_true', help='Print the validated folder without opening it.')
    args = parser.parse_args()
    try:
        if args.install:
            install()
        elif args.uri:
            folder = resolve_folder(args.uri)
            if args.resolve:
                print(folder)
            else:
                open_in_file_manager(folder)
        else:
            parser.error('Provide a folder link or --install.')
    except (ValueError, OSError, KeyError, subprocess.CalledProcessError) as error:
        print('Cannot open LDL folder: ' + str(error), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
