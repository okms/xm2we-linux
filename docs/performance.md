# Mac resource measurements

The 1.0 release code was tested on an Apple M4 Pro with 48 GiB of memory,
running macOS 27.2.1 on AC power. The app was signed and running from
Applications. The release packaging subsequently added license notices and
version metadata. The BLOOD sources were unchanged.

We measured the menu alone for 15 minutes, then opened the CPI editor with
`settings --cpi` and measured both processes for another 15 minutes.
The receiver reported a last-known battery reading around the test.
Treat these results as idle measurements. A live profile throughout the run
was not confirmed.

| Measurement | Menu alone | Menu + editor |
| --- | ---: | ---: |
| CPU, average (% of one core) | 0.076% | 0.169% |
| CPU, 95th percentile | 0.51% | 1.15% |
| CPU, highest one-second sample | 1.94% | 6.10% |
| Interrupt wakeups per second | 2.27 | 4.54 |
| Physical footprint at end | 13.8 MiB | 61.3 MiB |
| Highest sampled footprint | 14.6 MiB | 264.0 MiB |

The editor briefly used extra memory at launch. From 20 seconds into the
second phase to the end, the combined footprint went from 61.19 to 61.33 MiB.
No physical disk writes were attributed to either process during sampling.

## What changed

An earlier five-minute run on the same Mac showed sustained memory growth.
Menu-only footprint climbed from 26.5 to 52.8 MiB in 150 seconds. With the
editor open, combined CPU averaged 2.42% of a core and interrupt wakeups
averaged 73.8 per second. The runs differ in length and mouse activity.
They do not measure performance against the Windows application.

The menu now waits for events or the next read deadline. The editor submits
static frames without requesting continuous animation ticks. Both reuse
open receiver handles and drain temporary AppKit objects each cycle.
A separate one-minute, read-only test using the same BLOOD connection code
received all 120 battery replies. It opened the receiver twice, including
one deliberate reconnect after 60 requests. This checks receiver access
while the mouse can sleep. It does not exercise EEPROM writes.

## Method

Sample each PID at one-second intervals with macOS `proc_pid_rusage` and
`RUSAGE_INFO_V6`. Convert user and system ticks using `mach_timebase_info`.
Divide their combined delta by elapsed time for CPU. Compute wakeups from
`ri_interrupt_wkups` deltas and memory from `ri_phys_footprint`. Add the
two processes for each sample before calculating combined peaks. Cross-check
memory categories with `footprint -p PID`. These process measurements exclude
WindowServer and do not predict battery life.
