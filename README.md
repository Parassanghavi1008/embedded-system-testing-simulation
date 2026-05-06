# Embedded System Testing Simulation (Self-Initiated)

A Python-based automated testing framework that simulates device-level validation workflows for microcontroller-based systems.

## Overview

This project was self-initiated to demonstrate embedded testing practices without physical hardware. It simulates GPIO, ADC, UART, SPI, and I2C behaviour of four popular MCU families and exposes a REST-style API layer for interoperability testing.

## Key Features

- **Device-Level Simulation** – Faithful simulation of STM32, AVR, ESP32, and RP2040 peripherals
- **Test Scenario Engine** – 7 automated test scenarios covering power, I/O, ADC, UART, registers, fault injection, and API interop
- **Hardware-API Bridge** – REST-like command API (`GET`/`POST`) bridging test scripts to simulated firmware
- **I/O Validator** – Voltage, digital state, ADC range, UART frame, and register validators with tolerance thresholds
- **Fault Injection** – Simulate GPIO stuck-at faults and verify error-handling paths
- **HTML Reports** – Auto-generated test reports with pass/fail metrics and per-test durations

## Project Structure

```
embedded-system-testing-simulation/
├── main.py                         # CLI entry point
├── src/
│   ├── device_simulator/
│   │   └── microcontroller.py      # MCU simulator (GPIO, ADC, UART, registers)
│   ├── test_scenarios/
│   │   └── scenario_runner.py      # All 7 test scenarios
│   ├── api_bridge/
│   │   └── hardware_api.py         # REST-like hardware API bridge
│   └── validators/
│       └── io_validator.py         # I/O validation assertions
├── tests/
│   ├── test_microcontroller.py     # 14 unit tests
│   ├── test_hardware_api.py        # 10 integration tests
│   └── test_io_validator.py        # 9 validator tests
├── reports/
│   └── report_generator.py         # HTML report generator
├── configs/
│   ├── devices.json                # Supported device profiles
│   └── scenarios.json              # Scenario registry
└── requirements.txt
```

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/embedded-system-testing-simulation.git
cd embedded-system-testing-simulation
pip install -r requirements.txt
```

## Usage

```bash
# Run all test scenarios
python main.py

# Run a specific scenario
python main.py --scenario gpio_validation

# Target a different device profile
python main.py --device MCU_ESP32

# Generate HTML report
python main.py --report

# Verbose output
python main.py --verbose

# Run unit tests
pytest tests/ -v

# Run tests with coverage
pytest tests/ --cov=src --cov-report=term-missing
```

## Supported Devices

| ID          | Model         | Clock    | GPIO | ADC | VCC  |
|-------------|---------------|----------|------|-----|------|
| MCU_STM32   | STM32F4       | 168 MHz  | 16   | 8   | 3.3V |
| MCU_AVR     | ATmega328P    | 16 MHz   | 20   | 6   | 5.0V |
| MCU_ESP32   | ESP32-WROOM   | 240 MHz  | 34   | 18  | 3.3V |
| MCU_RP2040  | RP2040        | 133 MHz  | 26   | 4   | 3.3V |

## Test Scenarios

| Scenario           | Description                                              |
|--------------------|----------------------------------------------------------|
| `power_boot`       | Power-on sequence and boot-time API validation           |
| `gpio_validation`  | GPIO direction configuration, write, and read tests      |
| `adc_validation`   | ADC channel range and saturation boundary tests          |
| `uart_validation`  | UART loopback and frame length integrity tests           |
| `register_rw`      | Register read/write round-trip verification              |
| `fault_injection`  | GPIO stuck-at fault simulation and recovery              |
| `api_interop`      | Full interoperability test between hardware and API layer|

## Skills Demonstrated

- Simulated device-level validation workflows using Python scripts
- Designed test scenarios for microcontroller-based systems and I/O validation
- Performed interoperability testing between simulated hardware and APIs
- Fault injection and error-path coverage
- Structured test reporting and CI-ready pytest suites

## License

MIT
