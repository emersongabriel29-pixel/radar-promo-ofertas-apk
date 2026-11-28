"""Restore the already signed APK byte-for-byte; never sign or compile it."""
import base64
import hashlib
import json
from pathlib import Path
import zipfile
import zlib

root = Path(__file__).parent
meta = json.loads((root / 'transfer.json').read_text())
archive = root / 'source.zip'
assert hashlib.sha256(archive.read_bytes()).hexdigest() == meta['source_archive_sha256']
with zipfile.ZipFile(archive) as source_zip:
    source = source_zip.read('candidate.apk')
    (root / 'apksigner.jar').write_bytes(source_zip.read('apksigner.jar'))
assert hashlib.sha256(source).hexdigest() == meta['source_sha256']
literals = zlib.decompress(base64.b64decode(meta['compressed_literals'], validate=True))
parts = []
for operation in meta['operations']:
    assert len(operation) == 1
    if 'c' in operation:
        offset, count = operation['c']
        assert 0 <= offset <= offset + count <= len(source)
        parts.append(source[offset:offset + count])
    else:
        offset, count = operation['i']
        assert 0 <= offset <= offset + count <= len(literals)
        parts.append(literals[offset:offset + count])
restored = b''.join(parts)
assert len(restored) == meta['final_bytes']
assert hashlib.sha256(restored).hexdigest() == meta['final_sha256']
output = root / meta['file_name']
assert output.name == 'Radar_Promo_Ofertas_0.3.2_arm64_teste.apk'
output.write_bytes(restored)
(root / 'SHA256SUMS').write_text(meta['final_sha256'] + '  ' + output.name + '\n')
print('Original signed APK restored and SHA-256 verified:', meta['final_sha256'])
