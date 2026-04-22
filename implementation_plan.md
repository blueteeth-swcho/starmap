# Goal Description
Add satellite galaxies similar to the Magellanic Clouds to the 3D star map and enhance the star interaction so that when a star belonging to a constellation is selected, all stars in that constellation are displayed.

## Proposed Changes
### index.html (or main script section)
- **GALAXIES_DATA**: Add entries for the Large Magellanic Cloud (LMC) and Small Magellanic Cloud (SMC) with appropriate `name`, `ra`, `dec`, `mag`, and `size` values.
- **Star Click Handler**: Extend the existing star click logic to:
  1. Identify the constellation of the clicked star (`star.const`).
  2. Filter `STARS_DATA` for all stars with the same `const` value.
  3. Highlight or display those stars (e.g., increase size or change color) and show their information in the UI.
- **UI Updates**: Add a section in the info panel to list the additional stars of the constellation when a star is selected.

### assets (optional)
- Add texture images for LMC and SMC if custom textures are desired (fallback to a generic galaxy texture if not provided).

## Verification Plan
- **Manual Verification**:
  - Load the star map and confirm that LMC and SMC appear at the correct positions.
  - Click a star that belongs to a known constellation (e.g., Orion) and verify that all Orion stars are highlighted and listed.
- **Automated Checks** (if test framework exists):
  - Assert that `GALAXIES_DATA` contains two new entries with names containing "Magellanic".
  - Simulate a star click event and check that the UI updates include multiple stars from the same constellation.
