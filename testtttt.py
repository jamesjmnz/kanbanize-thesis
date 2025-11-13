import asyncio
from desktop_notifier import DesktopNotifier, DEFAULT_SOUND, Sound

async def test():
    notifier = DesktopNotifier()
    await notifier.send(
        title="Test Notification",
        message="If you see this, working!",
        sound=Sound(name="alarm.wav")
    )

asyncio.run(test())


print