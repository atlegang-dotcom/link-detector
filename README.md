# Link Detector

A small command-line tool written in Python that finds links inside a text file or a web page and checks whether each one actually loads.

Point it at a local file or a URL, and it extracts everything that looks like a link, requests each one, and reports the HTTP status and a short message for every link it found.

## Features

- Scans a **local file** or an **external URL** for links
- Recognises links with or without a scheme (`https://`, `http://`, `ftp://`, or bare domains like `example.com` and `www.example.com`)
- Requests each link and reports its HTTP status code and response headers
- Handles failed requests (HTTP errors and connection errors) without stopping the whole run
- Uses only the Python standard library, so there is nothing to install

## Requirements

- Python 3.8 or newer
- Internet access, since every detected link is requested live

## Getting started

```bash
git clone https://github.com/atlegang-dotcom/link-detector.git
cd link-detector
python link.py
```

## Usage

### Interactive mode

Run `link.py` and answer the prompts:

```
$ python link.py
Hello there, link detector here, happy to assist
do you want to check a local file resource or an external url resource?
choose 1 between file or url > file
Insert file path > sample_notes.txt
```

Type `file` or `url` (case does not matter), then enter a file path or a full URL.

### Use it as a module

```python
from helper import detectLinkInFile, detectLinkInUrl

report = detectLinkInFile("sample_notes.txt")
report = detectLinkInUrl("https://example.com")

print(report["result"])      # "There are N links found in this document"
for item in report["data"]:
    print(item["link"], item["status"], item["message"])
```

## Output

Both functions return a dictionary:

```python
{
    "result": "There are 3 links found in this document",
    "data": [
        {
            "link": "https://www.designhub.com/mockups/project-alpha",
            "status": 200,                  # HTTP status code, or "err" if the request failed to connect
            "headers": <HTTPMessage ...>,   # response headers, or "err"
            "message": "link works just fine"
        },
        # one entry per link found
    ]
}
```

| Field | Meaning |
|---|---|
| `link` | The link that was checked. Links without a scheme are checked as `https://<link>`. |
| `status` | The HTTP status code, or `"err"` if no response was received. |
| `headers` | The response headers, or `"err"` if no response was received. |
| `message` | `"link works just fine"` on success, otherwise the error reason. |

If the URL you pass to `detectLinkInUrl` cannot be loaded at all, the returned dictionary contains an error `result` message instead of a `data` list.

## Project structure

| File | Purpose |
|---|---|
| `link.py` | Interactive entry point: asks for a file or URL and prints the report |
| `helper.py` | Core logic: link pattern, link extraction, and link checking |
| `sample_notes.txt`, `research_data.txt`, `system_logs.txt`, `quick_ideas.txt`, `website_feedback.txt` | Sample inputs containing a mix of real, broken, and ambiguous links, useful for trying the tool |

## How it works

1. The input is read from a file, or downloaded from a URL and decoded as UTF-8.
2. A regular expression in `helper.py` extracts everything that looks like a link.
3. Links without a scheme are given an `https://` prefix.
4. Each link is requested with `urllib`, and the status code, headers, and a message are recorded.
5. The collected results are returned as a dictionary.

## Known limitations

These behaviours come from the current regular expression and request logic, and they are good candidates for improvement:

- **File extensions and version numbers are cut off.** The path part of the pattern does not accept dots, so `data.umich.edu/biomech/2023/set1.csv` is detected as `.../set1`, and `downloads/v2.1` as `downloads/v2`.
- **Ports and query strings are dropped.** `http://backup-server.local:8080/health` is detected as `http://backup-server.local`.
- **False positives.** Anything shaped like `word.word` can match, including IP addresses such as `192.168.1.105`.
- **No request timeout and no `User-Agent` header.** A slow server can make a check hang, and some sites reject requests that identify as the default Python client.
- **Links are checked one at a time**, and duplicates are not removed.
- **Some error messages are incomplete.** If a link cannot be loaded because of an error that has no `reason` attribute, or if a URL passed to `detectLinkInUrl` fails to load, the message may be missing or empty.
- **An invalid menu choice is not retried properly.** After a wrong option in `link.py`, the program asks again but then exits without using the answer.

## Roadmap ideas

- Tighter link pattern (extensions, ports, query strings, fragments)
- Request timeouts, a custom `User-Agent`, and concurrent checking
- Deduplicate links before checking
- Command-line arguments (`python link.py --file notes.txt`) alongside the interactive prompt
- Cleaner output, such as a table or JSON export
- Unit tests, using the sample files as fixtures

## Contributing

Issues and pull requests are welcome. For larger changes, please open an issue first to discuss what you would like to change.

## License

No license has been specified yet. Add a `LICENSE` file (for example MIT) to state how others may use this code.