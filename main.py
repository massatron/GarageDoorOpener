from myWifi import MyWifi
from door import *
from doorMonitor import *
from doorCommandListener import *
import time
import uasyncio as asyncio


# Entry point for the script

def main():
    wifi = MyWifi.create_instance_from_settings()
    door = Door.create_instance_from_settings()
    print(f"Door state before starting listener: {DoorState.state_string(door.current_state)}")
    doorCmdListener = DoorCommandListener(door, wifi, print_to_console=True)
    asyncio.run(start_server_with_monitoring(wifi, doorCmdListener))


async def start_server_with_monitoring(wifi, doorCmdListener):
    # Run the WiFi monitoring and command listener concurrently.
    # uasyncio cooperatively schedules these coroutines on a single thread,
    # which keeps the Pico code simple while still preventing either task
    # from blocking the other.
    monitor_task = asyncio.create_task(wifi.monitor_connection())
    server_task = asyncio.create_task(doorCmdListener.start())

    await asyncio.gather(monitor_task, server_task)

main()
