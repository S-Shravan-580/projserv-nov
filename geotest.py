# get_location_windows.py
import asyncio
import winsdk.windows.devices.geolocation as wdg

async def _get_coords_async():
    # Create Geolocator
    locator = wdg.Geolocator()
    # Optionally you can set desired accuracy:
    # locator.desired_accuracy = wdg.PositionAccuracy.high
    # This will call the WinRT GetGeopositionAsync() and return a Geoposition
    pos = await locator.get_geoposition_async()
    coord = pos.coordinate.point.position
    return coord.latitude, coord.longitude

def get_coords():
    try:
        return asyncio.run(_get_coords_async())
    except PermissionError:
        raise RuntimeError("Location permission denied by OS. Enable Location in Windows Settings.")
    except Exception as e:
        # RuntimeError can happen if permissions/foreground thread requirements are not met
        raise RuntimeError(f"Failed to get coordinates: {e}")

if __name__ == "__main__":
    print(get_coords())
