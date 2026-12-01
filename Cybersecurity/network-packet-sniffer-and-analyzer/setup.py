from setuptools import find_packages, setup
from pathlib import Path

setup(
    name="TrafficWatch",
    version="1.1.0",
    description="Offline PCAP protocol inspection and filtered export",
    long_description=Path("Readme.md").read_text(encoding="utf-8"),
    long_description_content_type="text/markdown",
    packages=find_packages(),
    python_requires=">=3.10",
    install_requires=["scapy>=2.5,<3", "colorama>=0.4,<1", "pyfiglet>=1.0,<2"],
    entry_points={"console_scripts": ["trafficwatch=app.trafficwatch:main"]},
)
