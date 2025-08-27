# from functions.get_file_content import get_file_content
# from functions.get_files_info import get_files_info
from functions.run_python import run_python_file
# from functions.write_file import write_file
import unittest

class TestGetFilesInfo(unittest.TestCase):
    # def test_get_files_info_calculator_dot(self):
    #     result = get_files_info("calculator", ".")
    #     print(result)
    #     self.assertTrue("Result for current directory:" in result)
    #     self.assertTrue("- main.py: file_size=" in result)
    #     self.assertTrue(" bytes, is_dir=False" in result)
    #     self.assertTrue("- tests.py: file_size=" in result)
    #     self.assertTrue("- pkg: file_size=" in result)
    #     self.assertTrue(" bytes, is_dir=True" in result)
    
    # def test_get_files_info_calculator_pkg(self):
    #     result = get_files_info("calculator", "pkg")
    #     print(result)
    #     self.assertTrue("Result for 'pkg' directory:" in result)
    #     self.assertTrue("- calculator.py: file_size=" in result)
    #     self.assertTrue(" bytes, is_dir=False" in result)
    #     self.assertTrue("- render.py: file_size=" in result)
    
    # def test_get_files_info_calculator_slash_bin(self):
    #     result = get_files_info("calculator", "/bin")
    #     print(result)
    #     self.assertTrue("Result for '/bin' directory:" in result)
    #     self.assertTrue('Error: Cannot list "/bin" as it is outside the permitted working directory' in result)
    
    # def test_get_files_info_calculator_dot_dot_slash(self):
    #     result = get_files_info("calculator", "../")
    #     print(result)
    #     self.assertTrue("Result for '../' directory:" in result)
    #     self.assertTrue('Error: Cannot list "../" as it is outside the permitted working directory' in result)

    # def test_get_file_content_calculator_lorem(self):
    #     result = get_file_content("calculator", "lorem.txt")
    #     print(result)
    #     self.assertTrue(' truncated at 10000 characters].' in result)

    # def test_get_file_content_calculator_main(self):
    #     result = get_file_content("calculator", "main.py")
    #     print(result)
    
    # def test_get_file_content_calculator_pkg_calculator(self):
    #     result = get_file_content("calculator", "pkg/calculator.py")
    #     print(result)

    # def test_get_file_content_calculator_slash_bin_slash_cat(self):
    #     result = get_file_content("calculator", "/bin/cat")
    #     print(result)

    # def test_get_file_content_calculator_pkg_does_not_exist(self):
    #     result = get_file_content("calculator", "pkg/does_not_exist.py")
    #     print(result)

    # def test_write_file_calculator_lorem(self):
    #     result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    #     print(result)

    # def test_write_file_calculator_pkg_morelorem(self):
    #     result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    #     print(result)

    # def test_write_file_calculator_slash_tmp_slash_temp(self):
    #     result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    #     print(result)

    def test_run_python_file_calculator_main(self):
        result = run_python_file("calculator", "main.py")
        print(result)

    def test_run_python_file_calculator_main_3_plus_5(self):
        result = run_python_file("calculator", "main.py", ["3 + 5"])
        print(result)
    
    def test_run_python_file_calculator_tests(self):
        result = run_python_file("calculator", "tests.py")
        print(result)

    def test_run_python_file_calculator_dot_dot_slash_main(self):
        result = run_python_file("calculator", "../main.py")
        print(result)

    def test_run_python_file_calculator_nonexistent(self):
        result = run_python_file("calculator", "nonexistent.py")
        print(result)


if __name__ == "__main__":
    unittest.main()
