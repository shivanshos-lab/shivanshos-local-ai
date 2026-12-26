# Reuse-first hardware assessment

Inventory what you already own before purchasing equipment. Use roles rather than device names.

| Candidate | First experiment | Limitation to check |
|---|---|---|
| Older laptop | CPU inference with small quantized models; notebooks | Cooling, battery condition, memory |
| Retired desktop | CPU inference or retrieval on local storage | Power draw and storage health |
| Used workstation / GPU PC | Accelerated inference | Driver support, VRAM, power supply |
| Small ARM computer | Edge inference or lightweight client | Architecture support, thermals, memory |

Start with a synthetic prompt and a small local model. Larger context windows increase memory needs; model weight size alone does not predict required RAM/VRAM. Run one job at a time, observe temperature and memory, and stop if the machine becomes unstable. Do not bypass thermal limits or use damaged batteries.

1. Check vendor support and firmware; keep an independently recoverable backup.
2. Check disk health and available storage with vendor or OS tooling; do not export raw logs.
3. Run the unprivileged readiness script. The GPU CLI flag indicates only that an executable exists; it does not prove a functional GPU.
4. Choose a role based on measured performance, stability and power—not age alone.
5. Avoid rebuilding an already working OS solely for the project.

Do not copy actual hostnames, hardware serials, network addresses, disk IDs or location details into public issues. Hardware categories are enough for a public comparison. Measure idle and load energy with an appropriate meter if available; report actual measurements instead of assuming that old hardware is automatically greener.
