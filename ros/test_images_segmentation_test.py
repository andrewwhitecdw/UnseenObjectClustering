import ast
import os
import unittest


SOURCE = os.path.join(os.path.dirname(__file__), 'test_images_segmentation.py')


class TestImageListener(unittest.TestCase):

    def test_run_network_uses_self_not_global_listener(self):
        self.assertTrue(os.path.isfile(SOURCE), SOURCE)
        with open(SOURCE) as f:
            tree = ast.parse(f.read())
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef) and node.name == 'run_network':
                for child in ast.walk(node):
                    if isinstance(child, ast.Name) and child.id == 'listener':
                        self.fail('run_network references the global listener object')
                return
        self.fail('run_network function not found')


if __name__ == '__main__':
