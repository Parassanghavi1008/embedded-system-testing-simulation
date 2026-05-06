#!/usr/bin/env python3
"""
Embedded System Testing Simulation
Entry point for running all test workflows.
"""

import sys
import argparse
from src.device_simulator.microcontroller import MicrocontrollerSimulator
from src.test_scenarios.scenario_runner import ScenarioRunner
from src.api_bridge.hardware_api import HardwareAPI
from src.validators.io_validator import IOValidator
from reports.report_generator import ReportGenerator


def parse_args():
    parser = argparse.ArgumentParser(
        description="Embedded System Testing Simulation Framework"
    )
    parser.add_argument(
        "--scenario", type=str, default="all",
        help="Test scenario to run (default: all)"
    )
    parser.add_argument(
        "--device", type=str, default="MCU_STM32",
        help="Target device model (default: MCU_STM32)"
    )
    parser.add_argument(
        "--report", action="store_true",
        help="Generate HTML report after tests"
    )
    parser.add_argument(
        "--verbose", action="store_true",
        help="Enable verbose output"
    )
    return parser.parse_args()


def main():
    args = parse_args()
    print("=" * 60)
    print("  Embedded System Testing Simulation Framework")
    print("=" * 60)

    # Initialise subsystems
    mcu   = MicrocontrollerSimulator(device_model=args.device, verbose=args.verbose)
    api   = HardwareAPI(mcu)
    val   = IOValidator(mcu)
    runner = ScenarioRunner(mcu, api, val, verbose=args.verbose)

    # Run scenarios
    results = runner.run(scenario=args.scenario)

    # Summary
    passed = sum(1 for r in results if r["status"] == "PASS")
    failed = sum(1 for r in results if r["status"] == "FAIL")
    print(f"\n✅ Passed: {passed}  ❌ Failed: {failed}  Total: {len(results)}")

    if args.report:
        gen = ReportGenerator(results)
        path = gen.generate()
        print(f"\n📄 Report saved → {path}")

    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
