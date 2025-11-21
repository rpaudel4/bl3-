import numpy as np
import random
from datetime import datetime
import h5py
from termcolor import colored

class MeasurementSystem:
    def __init__(self):
        self.MaxAttempts = 5
        self.dset_index = 0
        self.Creation_time = datetime.now().strftime('%Y_%m_%d_%H_%M_%S')
        self.file_name = self.Creation_time + ".hdf5"

        self.Data_dt = np.dtype([
            ('Time', 'S27'),
            ('Probe Depth (cm)', float),
            ('Probe Orient.', int),
            ('Probe Temp (C)', float),
            ('Readout Temp (C)', float),
            ('Bx (mT)', float),
            ('By (mT)', float),
            ('Bz (mT)', float)
        ])

        # Create HDF5 file
        with h5py.File(self.file_name, "w") as f:
            f.attrs['Creation Time'] = self.Creation_time
            f.create_dataset("Data", (0,), maxshape=(None,), dtype=self.Data_dt)

    def call_measurement(self, position, orientation):
       

        probe_dist = position
        probe_orient = orientation

         # Replace these with serial reading later
        xc = 9 + random.random()
        yc = 9 + random.random()
        zc = 3499 + random.random()
        hc = 20 + random.random()
        ed = 20 + random.random()
        ec = 20 + random.random()

        for attempt in range(self.MaxAttempts):
            try:
                dt = datetime.now().isoformat()
                print(colored("Successful!", 'green') + "\n")
                break
            except Exception as e:
                print(colored("Error: " + str(e), "red"))

        # Save to HDF5
        with h5py.File(self.file_name, "a") as f:
            dset = f['Data']
            dset.resize((self.dset_index + 1,))
            dset[self.dset_index] = (
                dt.encode(), probe_dist, probe_orient,
                hc, ec, xc, yc, zc
            )
            self.dset_index += 1
        print( position, orientation)

        return (dt, probe_dist, probe_orient, hc, ec, xc, yc, zc)


