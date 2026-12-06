"""


To run: 
PYTHONPATH=.:src python scripts/tests/run_sats_w_diff_forces.py
                                ^^^^^^^^^^^ You'll have to add this in yourself.
This scripts execute line:
PYTHONPATH=.:src python scripts/tests/run_sats_w_diff_forces.py
"""

from pathlib import Path
import runpy

# Execute run with no forces
no_force_model = {
    "script_name": "no_force_event_sat",
    "force_model": 0,
}

# Execute run with forces
yes_force_model = {
    "script_name": "yes_force_event_sat",
    "force_model": 1,
}

runpy.run_path("event_detection_configurable.py", init_globals=no_force_model)

runpy.run_path("event_detection_configurable.py", init_globals=yes_force_model)

