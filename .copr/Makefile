# COPR's make_srpm method: make -f .copr/Makefile srpm outdir=<dir> spec=<path>, as root
# in a Fedora chroot with network. Downloads the spec's remote sources, then builds the SRPM.
srpm:
	dnf -y install rpm-build rpmdevtools
	spectool -g -C $(dir $(spec)) $(spec)
	rpmbuild -bs --define "_sourcedir $(dir $(spec))" --define "_srcrpmdir $(outdir)" $(spec)
