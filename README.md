# webgpu
Repo to learn how webgpu works with simple programs

## Full execution steps

### 1. Requirements

| Need | Details |
|------|---------|
| Browser | Chrome/Edge 113+ (Windows, macOS, ChromeOS), Chrome 121+ on Android 12+, Firefox 141+ (Windows) / 145+ (Apple-silicon macOS), Safari 26+. |
| Web server | Python 3.8+ **or** Node.js 18+ (both used only to serve files). |
| GPU | Any GPU with up-to-date drivers. No GPU? Use Chrome's software adapter (see Linux / no-GPU below). |

Check support: open `chrome://gpu` and look for *WebGPU: Hardware accelerated*, or run Week 1 example A.

### 2. Start a local server (required)

WebGPU is only available in secure contexts. `http://localhost` is secure; `file://` is not and
also blocks ES modules. Pick one:

```bash
python3 serve.py                 # http://localhost:8000  (no-cache headers, correct MIME types)
python3 serve.py --port 9000     # another port
python3 serve.py --open          # also opens the guide in your browser
node serve.mjs                   # Node alternative, http://localhost:8000
node serve.mjs 9000
python3 -m http.server 8000      # plain Python alternative
npx http-server -p 8000 -c-1     # npm alternative
```
