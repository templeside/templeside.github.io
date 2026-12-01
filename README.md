# Chanwoong Jhon | Infrastructure & Platform Engineering

I build tools for engineers who operate networks, virtual desktops, and AI services. My [portfolio](https://templeside.github.io/) includes my industry projects, independent experiments, and earlier software work at UW–Madison.

- **Network automation.** I built a read-only Python SSH tool to check roughly 460 switches at one manufacturing site. It cut a three-hour connectivity audit to about twenty minutes.
- **Virtual desktops.** I operate roughly 2,000 Citrix desktops as part of the VDI team. For a bank's new 100-desktop environment, I co-designed the remote-access architecture with the project manager and vendor engineers and coordinated testing across teams; for the same bank's private cloud proposal, I recommended a three-server cluster that tolerates one host failure. The monitoring workbench I use locally distinguishes a successful connectivity check from a verified desktop service.
- **Research software.** I extended a Java/ImageJ tool to automate a manual data-parsing step for researchers tracking cell migration.

## Four-node inference benchmark

How does adding users change the time each person waits? I ran DeepSeek-V4.1-Flash with SGLang tensor parallelism on four RDMA-connected GB10 nodes in my personal lab. Each synthetic request had roughly 2,000 input tokens and generated 192 output tokens. I ran each concurrency setting three times.

![Median combined output rises while median per-request decode slows across eight concurrency settings.](benchmarks/four-node-inference.png)

| Measurement | One request | Twelve concurrent requests |
|---|---:|---:|
| Time to first token | 0.584 s | 3.723 s |
| Generation rate per request after the first token | 141.08 tokens/s | 48.71 tokens/s |
| Combined output over the full benchmark interval | 59.80 tokens/s | 243.55 tokens/s |

For the first two rows, I averaged requests within each run and took the median across three runs. For aggregate throughput, I divided all output tokens by the full elapsed benchmark interval for each run and took the median. The server delivered roughly four times as many tokens per second overall while each user waited longer and received text more slowly. The client timings leave open how much of the delay came from queueing, GPU execution, or transfers between nodes.

[Download the 24 benchmark runs](benchmarks/four-node-inference.csv) to compare all eight concurrency settings. Each row reports one run. To reproduce a table entry, filter by concurrency and take the median of that column’s three values.

To redraw the figure, run [the plotting script](benchmarks/plot_inference.py) with Python and Matplotlib 3.10.7 from a checkout of this repository.

## Run the website locally

From this repository, run `python3 -m http.server 8000` and open `http://localhost:8000`. GitHub Pages publishes the static HTML, CSS, and JavaScript from the root of `master`.

## 📄 License

Free to use and modify for personal and commercial purposes.
