# Hardware Integration

Payment and printer hardware must implement the interfaces in `app/modules/*/hardware/interface.py`.

Vendor SDK imports and protocol assumptions belong only in concrete hardware implementations. Bluetooth and scanner implementations should be added behind their existing module service boundaries.
