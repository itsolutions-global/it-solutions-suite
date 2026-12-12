import glob
import sys
import unittest

def main():
    test_files = sorted(glob.glob("products/**/test_*.py", recursive=True))
    print(f"Discovered {len(test_files)} test files.\n")
    passed_suites = 0
    total_tests = 0
    failures = []

    for tf in test_files:
        # Normalize path to python module name
        norm = tf.replace(".py", "").replace("\\", ".").replace("/", ".")
        try:
            suite = unittest.defaultTestLoader.loadTestsFromName(norm)
            runner = unittest.TextTestRunner(stream=open("nul", "w"), verbosity=0)
            res = runner.run(suite)
            total_tests += res.testsRun
            if res.wasSuccessful():
                passed_suites += 1
                print(f"  [PASS] {norm} ({res.testsRun} tests)")
            else:
                err_count = len(res.failures) + len(res.errors)
                failures.append((norm, err_count))
                print(f"  [FAIL] {norm} ({err_count} issues out of {res.testsRun} tests)")
        except Exception as e:
            failures.append((norm, str(e)))
            print(f"  [ERROR] {norm}: {e}")

    print(f"\n==========================================")
    print(f"Total Suites: {len(test_files)} | Passed: {passed_suites} | Failed: {len(failures)}")
    print(f"Total Tests Run: {total_tests}")
    print(f"==========================================")

if __name__ == "__main__":
    main()
