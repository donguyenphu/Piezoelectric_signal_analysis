# Iterations of data acquisition from Piezoelectric Sensor

## 1. Direct Serial Data Acquisition via a Microcontroller's COM Port

On the first version, we decided to use Bridge Rectifier Circuit to convert from AC, which is the voltage output of the Piezoelectric Sensor by flipping the negative half of the AC waveform so the output always maintains the same polarity. Below is the wiring diagram of a bridge rectifier circuit:

<img src = "../src/testing files/images/bridge_rectifier_online.jpg" width = "50%">

Here is our wiring of the circuit with Ultrasonic Sensor HC-SR04 for testing the extraction through ESP32's COM8 Port

<div style="display: flex; gap: 8px;">
    <div style="flex: 1;">
        <img src="../src/testing files/images/bridge_rectifier_V1.jpg"
             style="width: 100%; height: auto; aspect-ratio: 16/9; object-fit: cover;">
    </div>
    <div style="flex: 1;">
        <img src="../src/testing files/images/full_wiring_V1.jpg"
             style="width: 100%; height: auto; aspect-ratio: 16/9; object-fit: cover;">
    </div>
</div>

You can view the `test_data_extraction.ino` file of the sensor collecting the information by time in:
```
src/
└── testing files/
    └── get analog value using Serial Plotter/
        └──test_data_extraction.ino
```

You can view the `log_serial_practice.py` getting the information through the COM Port in:
```
src/
└── testing files/
    └── test data extraction files/
        └──log_serial_practice.py
```


