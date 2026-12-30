# coding: utf-8

import unittest

from runai.models.mnnvl_mode import MnnvlMode
from runai.models.workload_v2_configuration import WorkloadV2Configuration


class TestWorkloadV2ConfigurationDefaults(unittest.TestCase):
    def test_from_dict_uses_mnnvl_default(self):
        configuration = WorkloadV2Configuration.from_dict({})

        self.assertIsNotNone(configuration)
        self.assertEqual(MnnvlMode.NONE, configuration.mnnvl)


if __name__ == "__main__":
    unittest.main()
