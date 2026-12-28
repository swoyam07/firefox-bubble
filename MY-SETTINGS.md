# My Firefox bubble settings

Saved 2026-12-28, Firefox 162.0.2. This list is for reading, or for redoing the
settings by hand. The file that Firefox loads is `my-settings.tar.gz`.
Only settings that differ from Firefox's defaults are listed.

## Extensions
- uBlock Origin 1.78.2
- Privacy Badger 2026.9.15 (default options)
- DuckDuckGo Search & Tracker Protection 2026.12.4 (default options)

## uBlock Origin filter lists
- Built-in: uBlock filters, Badware risks, Privacy, Quick fixes, Unbreak
- Ads and tracking: EasyList, EasyPrivacy, Online Malicious URL Blocklist,
  Peter Lowe's list
- Extra protection: AdGuard/uBO URL Tracking Protection, Block Outsider
  Intrusion into LAN, Phishing URL Blocklist
- Cookie notices: EasyList/uBO only (2/4)
- Off: Social widgets, Annoyances, AdGuard/uBO Cookie Notices

## Privacy and security
- Enhanced Tracking Protection: Strict
  - Fix major site issues: on
  - Fix minor site issues: off
- Global Privacy Control (do not sell or share my data): on
- HTTPS-Only Mode: on in all windows
- DNS over HTTPS: Max Protection, Cloudflare
- Blocked by default: location, notifications, virtual reality, access to this
  device, access to the local network
- Clear form data on close: on
- Preloading links and pages: off
- DRM-controlled content: off

## Changed in about:config
- `webgl.disabled`: true (no 3D graphics for websites)
- `media.peerconnection.enabled`: false (no WebRTC, so no video calls)
- `pdfjs.enableScripting`: false (no scripts inside PDFs)

## Passwords and autofill
- Save passwords, fill passwords, suggest passwords, breach alerts: off
- Firefox Relay suggestions: off
- Fill addresses and payment cards: off

## Search and address bar
- Default search engine: DuckDuckGo
- Hidden engines: Google, Bing, Perplexity, Wikipedia
- Search suggestions: off
- Address bar suggestions off: history, bookmarks, open tabs, top sites,
  search engines, recent searches, quick actions
- Show search terms in the address bar: off

## AI and translation
- Chatbot, link previews, smart tab groups, translation, speech recognition,
  PDF image descriptions: off or blocked

## New tab page
- Off: logo, search box, shortcuts, sponsored items, widgets

## Look and behaviour
- Website appearance: dark
- Bookmarks bar: always shown
- Links open in: new windows instead of tabs
- Smooth scrolling, spellcheck, tab preview pictures: off
- Create tab groups by dragging: off
- Container tabs: off
- Confirm before quitting with Ctrl+Q: off
- Picture-in-picture button, keyboard media keys: off
- Downloads: ask where to save each file, ask what to do with new file types

## Set by the script, not by me
- Camera and microphone requests: blocked
- Telemetry and Firefox studies: off
- Everything is wiped on close, except changes made in edit mode
