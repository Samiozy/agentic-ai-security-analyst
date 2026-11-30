"""Local FTP teaching lab: synthetic public data, no writable FTP permissions.

Start explicitly; no scanner runs here. Stop with Ctrl+C. Install requirements-lab.txt.
"""
import argparse
import os
from pathlib import Path
from tempfile import TemporaryDirectory


def main():
    from pyftpdlib.authorizers import DummyAuthorizer
    from pyftpdlib.handlers import FTPHandler
    from pyftpdlib.servers import FTPServer
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--deny-anonymous', action='store_true')
    args = parser.parse_args()
    with TemporaryDirectory(prefix='colin-ftp-lab-') as root:
        Path(root, 'README.txt').write_text('Synthetic public teaching data only.\n')
        authorizer = DummyAuthorizer()
        if not args.deny_anonymous:
            authorizer.add_anonymous(root, perm='elr')
        class Handler(FTPHandler):
            pass
        Handler.authorizer = authorizer
        Handler.banner = 'Colin local FTP teaching lab (synthetic data)'
        bind_host = os.environ.get('LAB_BIND_HOST', '127.0.0.1')
        server = FTPServer((bind_host, 2121), Handler)
        server.max_cons = 8
        server.max_cons_per_ip = 8
        print(f'FTP lab listening on {bind_host}:2121; Ctrl+C to stop.', flush=True)
        try:
            server.serve_forever()
        finally:
            server.close_all()


if __name__ == '__main__':
    main()
