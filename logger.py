"""Write a short trace of live Pygame objects and gameplay events."""
import inspect
import json
from datetime import datetime
import pygame

_start = datetime.now()
_frame = 0
_state_log_initialized = False
_events_started = False


def snapshot(sprite):
    data = {"type": type(sprite).__name__}
    for key, attr in (("pos", "position"), ("vel", "velocity")):
        if hasattr(sprite, attr):
            data[key] = [round(x, 2) for x in getattr(sprite, attr)]
    if hasattr(sprite, "radius"):
        data["rad"] = sprite.radius
    if hasattr(sprite, "rotation"):
        data["rot"] = round(sprite.rotation, 2)
    return data


def write(path, append, **data):
    now = datetime.now()
    record = dict(timestamp=now.strftime("%H:%M:%S.%f")[:-3],
                  elapsed_s=int((now - _start).total_seconds()), frame=_frame)
    with open(path, "a" if append else "w") as file:
        print(json.dumps(record | data), file=file)


def log_state():
    global _frame, _state_log_initialized
    _frame += 1
    if _frame % 60 or _frame > 960:
        return
    frame_back = inspect.currentframe().f_back
    local_vars = frame_back.f_locals.copy()
    state = {}
    for key, value in local_vars.items():
        if isinstance(value, pygame.sprite.Group):
            state[key] = dict(count=len(value), sprites=[snapshot(s) for s in value.sprites()[:10]])
        elif not state and hasattr(value, "position"):
            state[key] = snapshot(value)
    write("game_state.jsonl", _state_log_initialized,
          screen_size=pygame.display.get_surface().get_size(), **state)
    _state_log_initialized = True


def log_event(event_type, **details):
    global _events_started
    write("game_events.jsonl", _events_started, type=event_type, **details)
    _events_started = True
