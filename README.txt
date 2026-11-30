DreamChild Garbhsanskar – Husband Harmony (Week 5 to 40)
=========================================================

index.html            Open this first. Shows all 36 weeks; tap any week to open it.
pages/                36 ready pages (week-05.html ... week-40.html).
                      Each page is a single self-contained file (photo included),
                      so you can copy just one page into the app if needed.
images/               The centre photo of every week as a separate JPG.
weeks-content.json    All content for all weeks in one file (title, original text,
                      7 tasks with tips, video links, image path). Use this if your
                      app loads content from data instead of separate HTML files.
template.html         The common design. The app can load this once and call
                      window.renderPage({...}) with one week's data from the JSON.
source/               Python scripts + content files used to build the pages.
                      Edit the weeks_content*.py files and run generate_weeks.py
                      to rebuild (needs the photos extracted from the PDFs).
extras/early-samples/ The first 5 samples made before the real PDFs arrived
                      (weeks 33-37 with placeholder content). Replaced by pages/.

Features on every page
- Original activity + suggestions text, extra sections (questions, steps, answers)
- 7 tasks as a tick-mark list, saved on the phone, confetti when all are done
- Video buttons where the PDF had links
- "Share with husband" button: makes an image card and opens WhatsApp/share sheet
- A-/A+ text size, read aloud (if the phone has a Gujarati/Hindi voice)

Optional hooks for the native app (only used if your app provides them)
- AppBridge.shareImage(dataUrl, text)   share the image from inside a WebView
- AppBridge.openUrl(url)                open video links
- AppBridge.onDayDone(week, task, done) a task was ticked / unticked
- AppBridge.onActivityDone(week, done)  the whole week was marked done

Note: the Gujarati font loads from Google Fonts, so pages need internet for the
font. Bundle "Hind Vadodara" in the app if it must work fully offline.
