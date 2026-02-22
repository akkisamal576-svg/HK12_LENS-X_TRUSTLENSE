# TODO: Fix Real URL Suggestion Feature

## Problem
The fake site detection is working but not providing real alternate sites because the `suggest_real_url()` function is too restrictive.

## Tasks
- [ ] 1. Enhance `suggest_real_url()` function in url_detector.py
  - [ ] Add partial brand name matching
  - [ ] Add brand + suspicious TLD detection
  - [ ] Improve fuzzy matching for brand detection
- [ ] 2. Test the changes
