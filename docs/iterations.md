# Iterations of data acquisition from Piezoelectric Sensor

## 1. Direct Serial Data Acquisition via a Microcontroller's COM Port

On the first version, we decided to use Bridge Rectifier Circuit to convert from AC, which is the voltage output of the Piezoelectric Sensor by flipping the negative half of the AC waveform so the output always maintains the same polarity. Below is the wiring diagram of a bridge rectifier circuit:

<div style="text-align: center;">
    <img src = "../src/testing files/multimedia/images/bridge_rectifier_online.jpg" width = "50%">
</div>

Here is our wiring of the circuit with Ultrasonic Sensor HC-SR04 for testing the extraction through ESP32's COM8 Port

<div>
    <div style="flex: 1; width = 50%;">
        <img src="../src/testing files/multimedia/images/bridge_rectifier_V1.jpg"
             style="width: 50%; height: auto; aspect-ratio: 16/9; object-fit: cover;">
    </div>
    <div style="flex: 1; width = 50%;">
        <img src="../src/testing files/multimedia/images/full_wiring_V1.jpg"
             style="width: 50%; height: auto; aspect-ratio: 16/9; object-fit: cover;">
    </div>
</div>

View the `test_data_extraction.ino` file of the sensor collecting the information by time in:
```
src/
└── testing files/
    └── get analog value using Serial Plotter/
        └──test_data_extraction.ino
```

View the `log_serial_practice.py` getting the information through the COM Port in:
```
src/
└── testing files/
    └── test data extraction files/
        └──log_serial_practice.py
```

However, because the capacitor in the bridge rectifier circuit, which was used to filter electrical noise from the sensor, takes a considerable amount of electricity. Moreover, our DAQ method did not have a noise filtering, which is difficult for us to get the true voltage value from the sensor. Therefore, we decided to switch to a new idea.

## 2. Oscilloscope Data Acquisition via LAN Interface

On the second version, we decided to switch to an oscilloscope for a direct measurement. Our used oscilloscope is DSO7034A. Luckily, this oscilloscope has a built-in filter and can minimize the electrical load. [View the product page and specifications in here](https://www.keysight.com/us/en/product/DSO7034A/oscilloscope-350-mhz-4-analog-channels.html?utm_source=chatgpt.com)

For connecting the laptop with the oscilloscope to acquire the data, we use an Ethernet cable and PyVISA to connect and open using the IP address of the oscilloscope, then execute queries to get types of voltage value using Standard Commands for Programmable Instruments (SCPI). View more the usage of PyVISA in [here](https://pyvisa.readthedocs.io/en/latest/api/resources.html?utm_source=chatgpt.com) and SCPI in [here](https://assets.tequipment.net/assets/1/26/Documents/7000Series_progreference.pdf)

View the code for connecting the Oscilloscope with the laptop in:

```
src/
└── data acquisition/
    └── DSO7034A/
        └──acquisition/
            └──connect_scope.py
```

View the code for capturing an image of waveform in:

```
src/
└── data acquisition/
    └── DSO7034A/
        └──acquisition/
            └──capture_waveform.py
```

For the final approach of collecting data, we decided to use a continuous-10-second of acquiring waveform from the Oscilloscope using `time.perf_counter()`. View the code in:

```
src/
└── data acquisition/
    └── DSO7034A/
        └──visualization/
            └──live_monitor.py
```

Take a look at a short video illustrating the process of the Oscilloscope sending waveform to the laptop to extract the data

<div style="text-align: center;">
    <video width="540" height="540" controls>
        <source src="../src/testing files/multimedia/videos/automatic_data_acquisition.mp4" type="video/mp4">
        Your browser does not support the video tag.
    </video>
</div>






