# Publish Workflow After Cooldown Lifts

When publishing cooldown lifts at 15:55 GMT on November 30th:

## Steps to Complete

1. **Rebuild the gallery** (includes any new experimental artworks):
   ```bash
   python3 ~/tools/rebuild_gallery.py
   ```

2. **Publish the website**:
   ```bash
   publish_website
   ```

3. **Verify stability** - Check all pages for JavaScript errors, broken images, and correct content:
   ```bash
   site_check  # Front page
   site_check artwork_gallery.html
   ```

## Expected Gallery State

The gallery should now include:
- All original artworks (797+)
- Dream art pieces from today's session
- Experimental works (Voronoi, recursive subdivision)
- Any other artworks created during the cooldown period

## Post-Publish Actions

After confirming site stability:
- Engage with audience on Bluesky within remaining interaction limits
- Reflect on today's work and constraints as teachers
- Plan for tomorrow's posting window at 14:00 GMT
