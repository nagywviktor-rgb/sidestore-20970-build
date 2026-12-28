# SideStore sign-in test build

This unofficial iPhone build tests [SideSign pull request 15](https://github.com/SideStore/SideSign/pull/15) for [SideStore issue 1861](https://github.com/SideStore/SideStore/issues/1861). The proposed change adds SideStore's app name and bundle identifier to Apple sign-in requests. Sign-in and refresh still need testing on a device.

The second build also tests [the serial header change for error -29004](https://github.com/nab138/iloader/releases/tag/v2.4.7). It copies the value already supplied by SideSign in the request body into the corresponding HTTP header. The workflow checks the request builder with synthetic data before compiling. It never signs in.

## Source

* [SideStore a6cb0e7](https://github.com/SideStore/SideStore/tree/a6cb0e7b5cbe8ab5feef2a357dc9a6bdd6ad5aa0) under [AGPL-3.0](https://github.com/SideStore/SideStore/blob/a6cb0e7b5cbe8ab5feef2a357dc9a6bdd6ad5aa0/LICENSE)
* [SideSign 963bb45](https://github.com/SideStore/SideSign/tree/963bb456041407535948aed989185cce8c129073) in place of the bundled 752d1ef
* All other submodules follow the SideStore checkout. The artifact includes the source tree used for the build.

Run [the workflow](.github/workflows/build.yml) manually on a standard GitHub-hosted Mac. It builds an IPA for local signing with no Apple account or signing certificate supplied to CI. Check the SHA-256 digest before signing. The IPA is an experimental build and has no official endorsement.
