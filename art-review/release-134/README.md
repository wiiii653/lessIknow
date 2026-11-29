# Stereo release 134

Release 134 packages the full graphics polish through prerelease 218 and
updates the ending's effects page to read
`REVERSING TUNNELS / PULSING RING`.

The XEX is 1,030,320 bytes. SHA-256
`756f5e41c8618eb80338bdea80c3f7a3d6b1aa0ba488a8cb840cff31b0c06d0e`.

The standard hardware packager uses the RUNAD handoff and the 64-bank
stereo layout. A segment comparison against prerelease 218 found 11 changed
bytes, all in the final card text staged at `$82A8–$8DCF`. Segment
addresses, loader bytes, art and music all match 218.

The updated card was captured at tick 56448 in Atari800 7.2.1, PAL 1088XE
with Altirra OS. [Final card capture](final-card-pal.png)

All 251 regression tests passed. The stereo POKEY trace matched prerelease
218 through the full track across 10,967,544 aligned bytes. The numbered
XEX contains 66 wrapped INITs, 64 staging clears and RUNAD at `$3FB0`.

The user reported that release 134 and prerelease 218 both work on
physical hardware. The machine configuration and extent of playback for
this report were not specified.
