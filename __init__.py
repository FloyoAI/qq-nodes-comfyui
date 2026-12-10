from .nodes import NODE_CLASS_MAPPINGS

import os
import folder_paths

# In the past we installed the extension by copying the extensions.js file to the web/extensions/qq-nodes folder, so we need to delete it if it exists when users upgrade to the new version.
application_root_directory = os.path.dirname(folder_paths.__file__)
application_web_extensions_directory = os.path.join(application_root_directory, "web", "extensions", "qq-nodes")
file_to_delete = os.path.join(application_web_extensions_directory, "extension.js")
if os.path.exists(file_to_delete):
    os.remove(file_to_delete)

WEB_DIRECTORY = "./js"

__all__ = ["NODE_CLASS_MAPPINGS", "WEB_DIRECTORY"]


# Floyo: these nodes are blocked on Floyo, so they are left out of this pack's node list.
_FLOYO_DISABLED_NODES = (
    "Load Lines From Text File",
)
for _floyo_mappings in (globals().get("NODE_CLASS_MAPPINGS"), globals().get("NODE_DISPLAY_NAME_MAPPINGS")):
    if isinstance(_floyo_mappings, dict):
        for _floyo_node in _FLOYO_DISABLED_NODES:
            _floyo_mappings.pop(_floyo_node, None)
