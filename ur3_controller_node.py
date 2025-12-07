#!/usr/bin/env python3
import json
import time

class SimulatedHardwareInterface:
    def __init__(self):
        self._gripper_state = "open"
        self._joint_angles = [0.0] * 6
        self._pose = {"x": 0.0, "y": 0.0, "z": 0.0, "roll": 0.0, "pitch": 0.0, "yaw": 0.0}
        self._held_object = None
        self._is_moving = False
        
        # Initial World State
        self._objects = {
            "red cube": {"x": 0.3, "y": 0.0, "z": 0.05},
            "blue cube": {"x": 0.3, "y": 0.2, "z": 0.05},
            "bowl": {"x": 0.0, "y": 0.4, "z": 0.0},
            "button": {"x": 0.5, "y": 0.5, "z": 0.05}
        }

    def set_ik_goal(self, pose):
        # Simulating trajectory execution time
        self._is_moving = True
        time.sleep(0.5) 
        self._pose = pose
        self._is_moving = False
        return True

    def set_fk_goal(self, joints):
        self._is_moving = True
        time.sleep(0.5)
        self._joint_angles = joints
        self._is_moving = False
        return True

    def set_gripper(self, state):
        self._gripper_state = state
        if state == "open":
            self._held_object = None
        return True
    
    @property
    def object_registry(self):
        return self._objects

    @property
    def pose(self):
        return self._pose
    
    @property
    def held_object(self):
        return self._held_object


class UR3Controller:
    def __init__(self):
        self.hw = SimulatedHardwareInterface()
        print("[System] UR3 Controller Online.")
    
    def _move(self, x, y, z, roll=0, pitch=0, yaw=0):
        target = {"x": x, "y": y, "z": z, "roll": roll, "pitch": pitch, "yaw": yaw}
        self.hw.set_ik_goal(target)
    
    def _gripper(self, open=True):
        state = "open" if open else "closed"
        self.hw.set_gripper(state)

    def pick_object(self, object_name):
        current = self.hw.held_object
        if current:
            return f"Error: Gripper occupied by {current}."
        
        objects = self.hw.object_registry
        if object_name not in objects:
            return f"Error: {object_name} not found."
        
        pos = objects[object_name]
        print(f"[  PICK  ] Target: {object_name} | Location: {pos}")
        
        self._move(pos['x'], pos['y'], pos['z'] + 0.15)
        
        self._gripper(open=True)
        self._move(pos['x'], pos['y'], pos['z'])
        
        self._gripper(open=False)
        self.hw._held_object = object_name 
        
        self._move(pos['x'], pos['y'], pos['z'] + 0.15)
        
        return f"OK: Picked {object_name}"

    def place_object(self, target_location_name=None, x=None, y=None, z=None):
        held = self.hw.held_object
        if not held:
            return "Error: Gripper empty."
            
        target_pos = {}
        if target_location_name:
            objects = self.hw.object_registry
            if target_location_name not in objects:
                 return f"Error: Location {target_location_name} unknown."
            target_pos = objects[target_location_name]
        elif all(v is not None for v in [x, y, z]):
            target_pos = {"x": x, "y": y, "z": z}
        else:
            return "Error: Invalid target parameters."
            
        print(f"[ PLACE  ] Target: {held} -> {target_pos}")
        
        self._move(target_pos['x'], target_pos['y'], target_pos['z'] + 0.15)
        self._move(target_pos['x'], target_pos['y'], target_pos['z'])
        self._gripper(open=True)
        self._move(target_pos['x'], target_pos['y'], target_pos['z'] + 0.15)
        
        return f"OK: Placed {held}"

    def press_button(self, button_name):
        objects = self.hw.object_registry
        if button_name not in objects:
            return f"Error: {button_name} not found."
            
        pos = objects[button_name]
        print(f"[  PRESS ] Target: {button_name}")
        
        self._move(pos['x'], pos['y'], pos['z'] + 0.10)
        self._move(pos['x'], pos['y'], pos['z'])
        self._move(pos['x'], pos['y'], pos['z'] + 0.10)
        
        return f"OK: Pressed {button_name}"

    def scan_env(self):
        return json.dumps(self.hw.object_registry)

controller = UR3Controller()

def dispatch_tool(tool_name, params):
    mapping = {
        "pick_object": controller.pick_object,
        "place_object": controller.place_object,
        "press_button": controller.press_button,
        "get_workspace_info": controller.scan_env
    }
    
    if tool_name in mapping:
        return mapping[tool_name](**params)
    return f"Error: Unknown tool {tool_name}"
