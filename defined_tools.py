tools_schema = [
    {
        "name": "pick_object",
        "description": "Moves the robotic arm to pick up a specified object. Handles approach, grasping, and lifting safely.",
        "parameters": {
            "type": "OBJECT",
            "properties": {
                "object_name": {
                    "type": "STRING",
                    "description": "The name of the object to pick up (e.g., 'red cube', 'blue cube'). Must match an item in the workspace."
                }
            },
            "required": ["object_name"]
        }
    },
    {
        "name": "place_object",
        "description": "Places the currently held object at a target location or specific coordinates. Use EITHER target_location_name OR x, y, z.",
        "parameters": {
            "type": "OBJECT",
            "properties": {
                "target_location_name": {
                    "type": "STRING",
                    "description": "Name of a location or object to place upon (e.g., 'bowl', 'plate')."
                },
                "x": {
                    "type": "NUMBER",
                    "description": "Target X coordinate."
                },
                "y": {
                    "type": "NUMBER",
                    "description": "Target Y coordinate."
                },
                "z": {
                    "type": "NUMBER",
                    "description": "Target Z coordinate."
                }
            }
        }
    },
    {
        "name": "press_button",
        "description": "Presses a button in the workspace. Use this instead of picking up a button.",
        "parameters": {
            "type": "OBJECT",
            "properties": {
                "button_name": {
                    "type": "STRING",
                    "description": "The name of the button to press (e.g., 'button')."
                }
            },
            "required": ["button_name"]
        }
    },
    {
        "name": "get_workspace_info",
        "description": "Scans the environment and returns a list of all visible objects and their positions.",
        "parameters": {
            "type": "OBJECT",
            "properties": {},
            "required": []
        }
    }
]
