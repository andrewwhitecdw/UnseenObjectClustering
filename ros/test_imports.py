import ast
import os
import unittest


SOURCE = os.path.join(os.path.dirname(__file__), 'test_images_segmentation.py')


class TestImports(unittest.TestCase):

    def test_no_unused_imports(self):
        self.assertTrue(os.path.isfile(SOURCE), SOURCE)
        unused = {
            'tf',
            'rosnode',
            'copy',
            'torch.nn.parallel',
            'torch.utils.data',
            'torch.nn',
        }
        with open(SOURCE) as f:
            tree = ast.parse(f.read())
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    self.assertNotIn(alias.name, unused, '{} is an unused import'.format(alias.name))


if __name__ == '__main__':
