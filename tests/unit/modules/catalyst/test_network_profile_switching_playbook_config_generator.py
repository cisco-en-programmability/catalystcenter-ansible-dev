# Copyright (c) 2020 Cisco and/or its affiliates.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

# Authors:
#   A Mohamed Rafeek <mabdulk2@cisco.com>
#   Madhan Sankaranarayanan <madhansansel@cisco.com>
#
# Description:
#   Unit tests for the Ansible module `network_profile_switching_playbook_config_generator`.
#   These tests cover various scenarios for generating YAML playbooks from
#   network profile switching configurations in Cisco Catalyst Center.

# Make coding more python3-ish
from __future__ import absolute_import, division, print_function

__metaclass__ = type
import logging
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch, mock_open

import yaml

from ansible_collections.cisco.catalystcenter.plugins.module_utils.catalystcenter import (
    CatalystCenterBase,
)
from ansible_collections.cisco.catalystcenter.plugins.modules import (
    network_profile_switching_playbook_config_generator,
)
from .catalystcenter_module import TestCatalystModule, set_module_args, loadPlaybookData


class TestNetworkProfileSwitchingPlaybookGenerator(TestCatalystModule):

    module = network_profile_switching_playbook_config_generator
    test_data = loadPlaybookData("network_profile_switching_playbook_config_generator")

    # Load all playbook configurations
    playbook_config_generate_all_profile = test_data.get(
        "playbook_config_generate_all_profile"
    )
    playbook_global_filter_profile_base = test_data.get(
        "playbook_global_filter_profile_base"
    )
    playbook_global_filter_template_base = test_data.get(
        "playbook_global_filter_template_base"
    )
    playbook_global_filter_site_base = test_data.get("playbook_global_filter_site_base")

    def setUp(self):
        super(TestNetworkProfileSwitchingPlaybookGenerator, self).setUp()

        self.mock_catalystcenter_init = patch(
            "ansible_collections.cisco.catalystcenter.plugins.module_utils.catalystcenter.CatalystCenterSDK.__init__"
        )
        self.run_catalystcenter_init = self.mock_catalystcenter_init.start()
        self.run_catalystcenter_init.side_effect = [None]
        self.mock_catalystcenter_exec = patch(
            "ansible_collections.cisco.catalystcenter.plugins.module_utils.catalystcenter.CatalystCenterSDK._exec"
        )
        self.run_catalystcenter_exec = self.mock_catalystcenter_exec.start()

        self.load_fixtures()

    def tearDown(self):
        super(TestNetworkProfileSwitchingPlaybookGenerator, self).tearDown()
        self.mock_catalystcenter_exec.stop()
        self.mock_catalystcenter_init.stop()

    def load_fixtures(self, response=None, device=""):
        """
        Load fixtures for network profile switching playbook config generator tests.
        """
        if "generate_all_configurations" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("all_switch_profiles"),
                self.test_data.get("cli_template_details_for_profile1"),
                self.test_data.get("get_site_list_for_profile1"),
                self.test_data.get("get_site_all"),
                self.test_data.get("template_attached_profile2"),
                self.test_data.get("site_attached_profile2"),
                self.test_data.get("get_site_all"),
            ]
        elif "generate_global_filter" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("all_switch_profiles"),
                self.test_data.get("template_attached_profile2"),
                self.test_data.get("site_attached_profile2"),
                self.test_data.get("get_site_all"),
            ]
        elif "generate_filter_template_base" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("all_switch_profiles"),
                self.test_data.get("cli_template_details_for_profile1"),
                self.test_data.get("get_site_list_for_profile1"),
                self.test_data.get("get_site_all"),
                self.test_data.get("template_attached_profile2"),
                self.test_data.get("site_attached_profile2"),
                self.test_data.get("get_site_all"),
            ]
        elif "generate_filter_site_base" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("all_switch_profiles"),
                self.test_data.get("cli_template_details_for_profile1"),
                self.test_data.get("get_site_list_for_profile1"),
                self.test_data.get("get_site_all"),
                self.test_data.get("template_attached_profile2"),
                self.test_data.get("site_attached_profile2"),
                self.test_data.get("get_site_all"),
            ]

    @patch("builtins.open", new_callable=mock_open)
    @patch("os.path.exists")
    def test_network_switch_profile_generate_all_configurations(
        self, mock_exists, mock_file
    ):
        """
        Test case for network switch profile generator when generating all profiles.
        This test case checks the behavior when generate_all_configurations is set to True,
        which should retrieve all switch profile with Day N template and Feature template
        and generate a complete YAML playbook profile file.
        """
        mock_exists.return_value = True

        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_version="2.3.7.9",
                catalystcenter_log=True,
                state="gathered",
                file_path="tmp/test_switch_profile_demo.yaml",
                file_mode="overwrite",
            )
        )
        result = self.execute_module(changed=True, failed=False)
        self.assertIn("YAML config generation Task succeeded", str(result.get("msg")))

    def _gather_profile_with_responses(
        self, output_path, templates, sites, changed=True, failed=False
    ):
        log_path = output_path.with_name("catalystcenter.log")
        set_module_args(
            dict(
                catalystcenter_host="192.0.2.1",
                catalystcenter_username="<username>",
                catalystcenter_password="<password>",
                catalystcenter_version="2.3.7.9",
                catalystcenter_log=True,
                catalystcenter_log_level="INFO",
                catalystcenter_log_file_path=str(log_path),
                catalystcenter_log_append=False,
                state="gathered",
                file_path=str(output_path),
                file_mode="overwrite",
                config=self.playbook_global_filter_profile_base,
            )
        )
        self.run_catalystcenter_init.side_effect = [None]
        self.run_catalystcenter_exec.side_effect = [
            self.test_data["all_switch_profiles"],
            templates,
            sites,
        ]
        logger = logging.Logger("logger")
        try:
            with (
                patch.dict(logging.Logger.manager.loggerDict, {"logger": logger}),
                patch.object(CatalystCenterBase, "_CatalystCenterBase__is_log_init", False),
            ):
                result = self.execute_module(changed=changed, failed=failed)
        finally:
            for handler in logger.handlers:
                handler.close()
        return result, log_path.read_text(encoding="utf-8")

    def test_gather_profile_with_no_templates_or_sites(self):
        with TemporaryDirectory() as output_dir:
            output_path = Path(output_dir) / "profile.yml"
            empty = {"response": [], "version": "1.0"}
            result, log_contents = self._gather_profile_with_responses(output_path, empty, empty)
            self.assertEqual(result["status"], "success")
            self.assertEqual(
                yaml.safe_load(output_path.read_text(encoding="utf-8")),
                {"config": [{"profile_name": "Test Profile BF1"}]},
            )
            info_logs = "\n".join(line for line in log_contents.splitlines() if " INFO " in line)
            self.assertIn("No Day-N CLI templates found for switch profile", info_logs)
            self.assertIn("No assigned sites found for switch profile", info_logs)
            self.assertNotIn(" ERROR ", log_contents)

            result, log_contents = self._gather_profile_with_responses(
                output_path, empty, empty, changed=False
            )
            self.assertEqual(result["status"], "ok")
            self.assertNotIn(" ERROR ", log_contents)

    def test_gather_profile_logs_malformed_attachment_responses(self):
        empty = {"response": []}
        cases = [
            ({"response": None}, empty, "Invalid CLI template response"),
            ({"response": [None]}, empty, "Invalid CLI template response"),
            (empty, {"version": "1.0"}, "Invalid site assignment response"),
            (empty, {"response": {}}, "Invalid site assignment response"),
        ]
        for templates, sites, expected_log in cases:
            with (
                self.subTest(templates=templates, sites=sites),
                TemporaryDirectory() as output_dir,
            ):
                output_path = Path(output_dir) / "profile.yml"
                _result, log_contents = self._gather_profile_with_responses(
                    output_path, templates, sites
                )
                errors = [line for line in log_contents.splitlines() if " ERROR " in line]
                self.assertEqual(len(errors), 1, errors)
                self.assertIn(expected_log, errors[0])

    def test_gather_profile_fails_on_attachment_api_errors(self):
        empty = {"response": []}
        api_failure = RuntimeError("Simulated GET failure")
        cases = [
            (api_failure, empty, "retrieve_cli_templates_attached_to_a_network_profile"),
            (
                empty,
                api_failure,
                "retrieves_the_list_of_sites_that_the_given_network_profile_for_sites_"
                "is_assigned_to",
            ),
        ]
        for templates, sites, api_function in cases:
            with self.subTest(api_function=api_function), TemporaryDirectory() as output_dir:
                output_path = Path(output_dir) / "profile.yml"
                result, log_contents = self._gather_profile_with_responses(
                    output_path, templates, sites, failed=True
                )
                self.assertIn("GET API call", result["msg"])
                self.assertIn(api_function, result["msg"])
                self.assertIn(" ERROR ", log_contents)
                self.assertFalse(output_path.exists())

    @patch("builtins.open", new_callable=mock_open)
    @patch("os.path.exists")
    def test_network_switch_profile_generate_global_filter(
        self, mock_exists, mock_file
    ):
        """
        Test case for network switch profile generator when global filter profiles.
        This test case checks the behavior when generate_all_configurations is set to True,
        which should retrieve all switch profile with Day N template and Feature template
        and generate a complete YAML playbook profile file.
        """
        mock_exists.return_value = True

        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_version="3.1.3.0",
                catalystcenter_log=True,
                state="gathered",
                file_path="tmp/network_profile_switching_workflow_playbook_profilebase.yml",
                file_mode="overwrite",
                config=self.playbook_global_filter_profile_base,
            )
        )
        result = self.execute_module(changed=True, failed=False)
        self.assertIn("YAML config generation Task succeeded", str(result.get("msg")))

    @patch("builtins.open", new_callable=mock_open)
    @patch("os.path.exists")
    def test_network_switch_profile_generate_filter_template_base(
        self, mock_exists, mock_file
    ):
        """
        Test case for network switch profile generator when global filter profiles.
        This test case checks the behavior when generate_all_configurations is set to True,
        which should retrieve all switch profile with Day N template and Feature template
        and generate a complete YAML playbook profile file.
        """
        mock_exists.return_value = True

        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_version="3.1.3.0",
                catalystcenter_log=True,
                state="gathered",
                file_path="tmp/network_profile_switching_workflow_playbook_templatebase.yml",
                file_mode="overwrite",
                config=self.playbook_global_filter_template_base,
            )
        )
        result = self.execute_module(changed=True, failed=False)
        self.assertIn("YAML config generation Task succeeded", str(result.get("msg")))

    @patch("builtins.open", new_callable=mock_open)
    @patch("os.path.exists")
    def test_network_switch_profile_generate_filter_site_base(
        self, mock_exists, mock_file
    ):
        """
        Test case for network switch profile generator when global filter profiles.
        This test case checks the behavior when generate_all_configurations is set to True,
        which should retrieve all switch profile with Day N template and Feature template
        and generate a complete YAML playbook profile file.
        """
        mock_exists.return_value = True

        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_version="3.1.3.0",
                catalystcenter_log=True,
                state="gathered",
                file_path="tmp/network_profile_switching_workflow_playbook_sitebase.yml",
                file_mode="overwrite",
                config=self.playbook_global_filter_site_base,
            )
        )
        result = self.execute_module(changed=True, failed=False)
        self.assertIn("YAML config generation Task succeeded", str(result.get("msg")))
