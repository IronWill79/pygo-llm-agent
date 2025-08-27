from functions.get_files_info import get_files_info
import unittest

class TestGetFilesInfo(unittest.TestCase):
    def test_calculator_dot(self):
        result = get_files_info("calculator", ".")
        print(result)
        self.assertTrue("Result for current directory:" in result)
        self.assertTrue("- main.py: file_size=" in result)
        self.assertTrue(" bytes, is_dir=False" in result)
        self.assertTrue("- tests.py: file_size=" in result)
        self.assertTrue("- pkg: file_size=" in result)
        self.assertTrue(" bytes, is_dir=True" in result)
    
    def test_calculator_pkg(self):
        result = get_files_info("calculator", "pkg")
        print(result)
        self.assertTrue("Result for 'pkg' directory:" in result)
        self.assertTrue("- calculator.py: file_size=" in result)
        self.assertTrue(" bytes, is_dir=False" in result)
        self.assertTrue("- render.py: file_size=" in result)
    
    def test_calculator_slash_bin(self):
        result = get_files_info("calculator", "/bin")
        print(result)
        self.assertTrue("Result for '/bin' directory:" in result)
        self.assertTrue('Error: Cannot list "/bin" as it is outside the permitted working directory' in result)
    
    def test_calculator_dot_dot_slash(self):
        result = get_files_info("calculator", "../")
        print(result)
        self.assertTrue("Result for '../' directory:" in result)
        self.assertTrue('Error: Cannot list "../" as it is outside the permitted working directory' in result)


if __name__ == "__main__":
    unittest.main()
