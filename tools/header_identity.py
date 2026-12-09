"""Convert relative SDK KLIB header metadata to discovery inventory identities."""
import re


def sdk_header_identity(path):
    if path.startswith('usr/include/'):
        return ('standalone', 'usr/include', path.removeprefix('usr/include/'))
    if path.startswith('System/Library/Frameworks/') and '/Headers/' in path:
        owner = '/'.join(re.findall(r'(?:^|/)([^/]+)\.framework/', path))
        if owner:
            return ('framework', owner, path.rsplit('/Headers/', 1)[1])
    return None
