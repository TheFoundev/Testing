from __future__ import absolute_import

from setuptools import find_packages, setup
import mindns

setup(
    name='mini-dns-server',
    description='A local UDP DNS caching resolver with SQLite storage.',
    version=mindns.__version__,
    packages=find_packages(include=('mindns', 'mindns.*', 'scripts', 'scripts.*')),
    install_requires=['dnslib>=0.9.24,<1.0'],
    python_requires='>=3.8',
    entry_points={'console_scripts': ['mdns=scripts.mdns:main']},
)
