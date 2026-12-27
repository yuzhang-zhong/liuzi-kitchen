# Security Policy

## Reporting a problem

Please open an issue at https://github.com/yuzhang-zhong/liuzi-kitchen/issues.
If the details should not be public, open an issue that only asks for a private way to reach me and leave the details out. I'll reply there.

Fixes go to the `main` branch; only the latest version there is supported.

## What the plugin does on your machine

Liuzi Kitchen is a Markdown skill plus three small Python scripts (`grocery_planner.py`, `meal_check.py`, `value_compare.py`). They use only the Python standard library.

- **Reads:** only the command-line arguments you pass (ingredients, amounts, prices). It does not open files.
- **Writes:** nothing to disk. Results are printed to the terminal.
- **Network:** none. No network requests, no telemetry.
- **Shell commands:** none. The scripts do not start other programs.

What you tell your coding agent about your meals, allergies or budget goes wherever that agent sends its context, for example to the model provider you use. The plugin itself does not send it anywhere.

## Food safety

Allergen and leftover checks are general guidance, not medical advice. If you have a serious allergy, read the label and follow your doctor's advice.
