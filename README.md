# Piezoelectric_signal_analysis

An undergraduate engineering research project investigating the frequency-dependent electromechanical response of a piezoelectric ceramic–brass disc through analytical modeling, experimental characterization, and numerical validation.

The project develops a coupled electromechanical framework based on laminated circular plate mechanics and modal vibration theory to characterize the voltage response of a 27 mm piezoelectric disc subjected to mechanical excitation from a vibrating speaker diaphragm. An adjustable 3D-printed PLA fixture was designed to establish and maintain the experimental contact configuration.

Experimental data were acquired using an Agilent DSO7034A digital oscilloscope, automated through Python, PyVISA, and SCPI over Ethernet. A frequency sweep spanning 170–770 Hz across 61 excitation frequencies was conducted to characterize maximum, minimum, peak-to-peak, and RMS voltage responses.

A unified, physically informed steady-state voltage function was developed using nonlinear least-squares calibration, combining an effective frequency-response model, Chebyshev polynomial approximation, and harmonic reconstruction. The resulting model describes all four voltage quantities using a single calibrated function, achieving coefficients of determination (R²) between 0.9967 and 0.9977, with held-out-frequency R² values between 0.9958 and 0.9969.

The experimental response exhibits a pronounced voltage peak at 470 Hz, motivating further investigation into the dynamic behavior of the complete speaker–disc–holder assembly. An inverse electromechanical formulation was also derived to reconstruct the fundamental modal excitation force from the measured voltage response, with its absolute magnitude remaining conditional on independently unverified mechanical parameters.

The project demonstrates an integrated approach to experimental instrumentation, electromechanical system modeling, signal analysis, and model validation, while identifying the limitations of voltage-only force reconstruction and establishing a foundation for future experiments involving direct force measurement and independently characterized mechanical dynamics.

Access the `important_files.md` for links to important documents of the project in:
```
docs/
└── important_files.md
```

<strong>Research period:</strong> October – December 2026

<strong>Institution:</strong> Bucknell University, College of Engineering

<strong>Research team:</strong> [Khanh Nguyen](https://www.linkedin.com/in/khanh-nguyen-bucknell/), [Michael Do](https://www.linkedin.com/in/michaeldo/), [Tom Nguyen](https://www.linkedin.com/in/nguyen1kkg/), [Thanh Nguyen](https://www.linkedin.com/in/thanh-nguyen-mech/)
