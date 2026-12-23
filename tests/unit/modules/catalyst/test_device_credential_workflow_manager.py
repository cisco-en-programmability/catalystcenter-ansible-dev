# Copyright (c) 2024 Cisco and/or its affiliates.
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

# Make coding more python3-ish
from __future__ import absolute_import, division, print_function

__metaclass__ = type
import json
import logging
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import Mock, patch

import yaml
from ansible.module_utils.basic import AnsibleModule

from ansible_collections.cisco.catalystcenter.plugins.modules import (
    device_credential_workflow_manager,
)
from .catalystcenter_module import TestCatalystModule, set_module_args, loadPlaybookData


class TestCatalystCenterCredentialWorkflow(TestCatalystModule):

    module = device_credential_workflow_manager
    test_data = loadPlaybookData("device_credential_workflow_manager")
    playbook_config_creation = test_data.get("playbook_config_creation")
    playbook_config_deletion = test_data.get("playbook_config_deletion")
    playbook_config_assign = test_data.get("playbook_config_assign")
    playbook_config_apply = test_data.get("playbook_config_apply")
    playbook_invalid_cli = test_data.get("playbook_invalid_cli")

    def setUp(self):
        super(TestCatalystCenterCredentialWorkflow, self).setUp()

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
        super(TestCatalystCenterCredentialWorkflow, self).tearDown()
        self.mock_catalystcenter_exec.stop()
        self.mock_catalystcenter_init.stop()

    def load_fixtures(self, response=None, device=""):
        """
        Load fixtures for user.
        """
        if "creation" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("creation_task_details"),
                self.test_data.get("create_task_response_1"),
                self.test_data.get("create_task_response_2"),
                self.test_data.get("create_task_response_1"),
                self.test_data.get("create_task_response_2"),
                self.test_data.get("create_task_response_1"),
                self.test_data.get("create_task_response_2"),
                self.test_data.get("create_task_response_1"),
                self.test_data.get("create_task_response_2"),
                self.test_data.get("create_task_response_1"),
                self.test_data.get("create_task_response_2"),
                self.test_data.get("create_task_response_1"),
                self.test_data.get("create_task_response_2"),
            ]

        if "deletion" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("global_credentials"),
                self.test_data.get("deletion_task_detail"),
                self.test_data.get("deletion_task_response"),
                self.test_data.get("deletion_task_detail"),
                self.test_data.get("deletion_task_response"),
                self.test_data.get("deletion_task_detail"),
                self.test_data.get("deletion_task_response"),
                self.test_data.get("deletion_task_detail"),
                self.test_data.get("deletion_task_response"),
                self.test_data.get("deletion_task_detail"),
                self.test_data.get("deletion_task_response"),
                self.test_data.get("deletion_task_detail"),
                self.test_data.get("deletion_task_response"),
                self.test_data.get("deletion_task_response"),
                self.test_data.get("deletion_task_response"),
            ]

        if "assign_cred_1" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_site_1"),
                self.test_data.get("get_site_2"),
                self.test_data.get("global_assign_cred"),
                self.test_data.get("assign_task_details"),
                self.test_data.get("assign_task_response_1"),
                self.test_data.get("assign_task_response_2"),
                self.test_data.get("assign_task_response_1"),
                self.test_data.get("assign_task_response_2"),
                self.test_data.get("assign_task_response_1"),
                self.test_data.get("assign_task_response_2"),
                self.test_data.get("assign_task_response_1"),
                self.test_data.get("assign_task_response_2"),
                self.test_data.get("assign_task_response_1"),
                self.test_data.get("assign_task_response_2"),
                self.test_data.get("assign_task_response_1"),
                self.test_data.get("assign_task_response_2"),
            ]

        if "assign_cred_2" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_site_1"),
                self.test_data.get("get_site_2"),
                self.test_data.get("global_assign_cred"),
                self.test_data.get("assign_task_details"),
                self.test_data.get("assign_task_response_1"),
                self.test_data.get("assign_task_response_2"),
                self.test_data.get("assign_task_response_1"),
                self.test_data.get("assign_task_response_2"),
                self.test_data.get("assign_task_response_1"),
                self.test_data.get("assign_task_response_2"),
                self.test_data.get("assign_task_response_1"),
                self.test_data.get("assign_task_response_2"),
                self.test_data.get("assign_task_response_1"),
                self.test_data.get("assign_task_response_2"),
                self.test_data.get("assign_task_response_1"),
                self.test_data.get("assign_task_response_2"),
            ]

        if "already_sync_cred" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_site_1"),
                self.test_data.get("global_assign_cred"),
                self.test_data.get("get_site_assigned_network_devices"),
                self.test_data.get("get_sync_status"),
                self.test_data.get("sync_network_devices_credential"),
                self.test_data.get("get_assigned_cred"),
                self.test_data.get("get_assigned_cred"),
                self.test_data.get("get_assigned_cred"),
            ]

        if "update_verify" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("global_credential_updation"),
                self.test_data.get("updation_task_details"),
                self.test_data.get("update_task_response"),
                self.test_data.get("global_assign_cred"),
            ]

        if "apply_sync" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("apply_get_sites"),
                self.test_data.get("global_assign_cred"),
                self.test_data.get("apply_get_site_assigned_network_devices"),
                self.test_data.get("sync_status"),
                self.test_data.get("assigned_cred_to apply"),
                self.test_data.get("sync_network_devices_credential_2"),
                self.test_data.get("sync_task_response_1"),
                self.test_data.get("sync_task_response_2"),
                self.test_data.get("sync_task_response_1"),
                self.test_data.get("sync_task_response_2"),
                self.test_data.get("sync_task_response_1"),
                self.test_data.get("sync_task_response_2"),
                self.test_data.get("sync_task_response_1"),
                self.test_data.get("sync_task_response_2"),
            ]

        if "get_device_cred_exception" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("apply_get_sites"),
                Exception(),
                self.test_data.get("global_credential_updation"),
                self.test_data.get("global_assign_cred"),
            ]

        if "invalid_site" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                Exception(),
            ]

        if "invalid_cli" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = []

        if "invalid_site_response" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_site_3"),
            ]

        if "invalid_site_response_2" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_site_1"),
            ]

    def test_device_credentials_workflow_manager_creation(self):
        """
        Test case for device credential workflow manager when creating a device credential.

        This test case checks the behavior of the device credential workflow manager when creating a new device credentials in the specified Catalyst Center.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                catalystcenter_version="2.3.5.3",
                config=self.playbook_config_creation,
            )
        )
        result = self.execute_module(changed=True, failed=False)
        print(result["response"][0])
        self.assertEqual(
            result["response"][0]["global_credential"]["Creation"]["msg"],
            "Global Credential Created Successfully",
        )

    def test_snmpv3_authnopriv_creation(self):
        auth_password = "TEST-ONLY-AUTH-PASSWORD"
        set_module_args(
            dict(
                catalystcenter_host="192.0.2.1",
                catalystcenter_username="test-user",
                catalystcenter_password="TEST-ONLY-CONTROLLER-PASSWORD",
                catalystcenter_version="2.3.5.3",
                catalystcenter_debug=True,
                catalystcenter_log=True,
                catalystcenter_log_level="DEBUG",
                _ansible_no_log=False,
                state="merged",
                config=[
                    {
                        "global_credential_details": {
                            "snmp_v3": [
                                {
                                    "description": "Test SNMPv3 credential",
                                    "username": "test-snmp-user",
                                    "snmp_mode": "AUTHNOPRIV",
                                    "auth_type": "SHA",
                                    "auth_password": auth_password,
                                }
                            ]
                        }
                    }
                ],
            )
        )

        # Use Ansible's real serialization, including its automatic invocation data.
        self.mock_module.stop()
        output = StringIO()
        custom_log = StringIO()
        logger = logging.Logger("logger")
        with (
            patch.dict(logging.Logger.manager.loggerDict, {"logger": logger}),
            patch.object(logging, "FileHandler", return_value=logging.StreamHandler(custom_log)),
            patch.object(self.module.CatalystCenterBase, "_CatalystCenterBase__is_log_init", False),
            patch.object(AnsibleModule, "log") as ansible_log,
            redirect_stdout(output),
            self.assertRaises(SystemExit) as exit_status,
        ):
            self.module.main()

        self.assertEqual(exit_status.exception.code, 0)
        self.assertFalse(auth_password in output.getvalue(), "Password leaked in module JSON")
        result = json.loads(output.getvalue())
        self.assertTrue(result["changed"])
        creation = result["response"][0]["global_credential"]["Creation"]["response"]
        self.assertFalse("authPassword" in creation["snmpV3"][0])
        self.assertTrue(bool(custom_log.getvalue()), "Custom logging did not run")
        self.assertFalse(auth_password in custom_log.getvalue(), "Password leaked in custom logs")
        self.assertFalse(
            any(auth_password in str(call) for call in ansible_log.call_args_list),
            "Password leaked in Ansible invocation logging",
        )
        sdk_params = self.run_catalystcenter_init.call_args.kwargs["params"]
        self.assertFalse(sdk_params["catalystcenter_debug"])

        self.run_catalystcenter_exec.assert_any_call(
            family="discovery",
            function="create_global_credentials",
            op_modifies=True,
            params={
                "snmpV3": [
                    {
                        "description": "Test SNMPv3 credential",
                        "username": "test-snmp-user",
                        "snmpMode": "AUTHNOPRIV",
                        "authType": "SHA",
                        "authPassword": auth_password,
                    }
                ]
            },
        )

    def test_legacy_https_names_preserve_descriptions_when_rotating_passwords(self):
        https_read = {
            "id": "test-read-id",
            "description": "Existing HTTPS Read",
            "username": "test-read-user",
            "port": 443,
        }
        https_write = {
            "id": "test-write-id",
            "description": "Existing HTTPS Write",
            "username": "test-write-user",
            "port": 8443,
        }
        read_password = "TEST-ONLY-HTTPS-READ-PASSWORD"
        write_password = "TEST-ONLY-HTTPS-WRITE-PASSWORD"
        self.run_catalystcenter_exec.side_effect = [
            {"response": {"httpsRead": [https_read], "httpsWrite": [https_write]}},
            self.test_data["creation_task_details"],
            {"response": {"progress": "Global credential update performed.", "isError": False}},
        ]
        set_module_args(
            dict(
                catalystcenter_host="192.0.2.1",
                catalystcenter_username="test-user",
                catalystcenter_password="TEST-ONLY-CONTROLLER-PASSWORD",
                catalystcenter_version="2.3.5.3",
                state="merged",
                config=[
                    {
                        "global_credential_details": {
                            "https_read": [
                                {
                                    "id": https_read["id"],
                                    "name": "Legacy HTTPS Read",
                                    "password": read_password,
                                }
                            ],
                            "https_write": [
                                {
                                    "id": https_write["id"],
                                    "name": "Legacy HTTPS Write",
                                    "password": write_password,
                                }
                            ],
                        }
                    }
                ],
            )
        )

        result = self.execute_module(changed=True)
        updates = result["response"][0]["global_credential"]["Update"]["response"]
        self.assertEqual(updates, [{"httpsRead": https_read, "httpsWrite": https_write}])

        self.run_catalystcenter_exec.assert_any_call(
            family="discovery",
            function="update_global_credentials_v2",
            op_modifies=True,
            params={
                "httpsRead": {**https_read, "password": read_password},
                "httpsWrite": {**https_write, "password": write_password},
            },
        )

    def test_https_credential_documentation_accepts_legacy_name(self):
        options = yaml.safe_load(self.module.DOCUMENTATION)["options"]
        global_details = options["config"]["suboptions"]["global_credential_details"]

        for credential_type in ("https_read", "https_write"):
            with self.subTest(credential_type=credential_type):
                suboptions = global_details["suboptions"][credential_type]["suboptions"]
                self.assertEqual(suboptions["name"]["type"], "str")
                self.assertEqual(suboptions["description"]["type"], "str")
                self.assertFalse(suboptions["description"].get("required", False))

    def test_device_credentials_workflow_manager_deletion(self):
        """
        Test case for device credential workflow manager when deleting a device credential.

        This test case checks the behavior of the device credential workflow manager when deleting a device credentials in the specified Catalyst Center.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="deleted",
                config_verify=True,
                catalystcenter_version="2.3.5.3",
                config=self.playbook_config_deletion,
            )
        )
        result = self.execute_module(changed=True, failed=False)
        print(result)
        self.assertEqual(
            result["response"][0]["global_credential"]["Deletion"]["msg"],
            "Global Device Credentials Deleted Successfully",
        )

    def test_device_credentials_workflow_manager_assign_cred_1(self):
        """
        Test case for device credential workflow manager when assigning a device credential to site in catalystcenter_version="2.3.7.6".

        This test case checks the behavior of the device credential workflow manager when assigning a device credential to site
        in the specified Catalyst Center.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_version="2.3.5.3",
                catalystcenter_log=True,
                state="merged",
                config=self.playbook_config_assign,
            )
        )
        result = self.execute_module(changed=True, failed=False)
        print(result)
        self.assertEqual(
            result["response"][0]["assign_credential"]["Assign Credentials"]["msg"],
            "Device Credential Assigned to a site is Successfully",
        )

    def test_device_credentials_workflow_manager_assign_cred_2(self):
        """
        Test case for device credential workflow manager when assigning a device credential to site in catalystcenter_version="2.3.5.3".

        This test case checks the behavior of the device credential workflow manager when assigning
        a device credential to site in the specified Catalyst Center.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_version="2.3.5.3",
                catalystcenter_log=True,
                state="merged",
                config=self.playbook_config_assign,
            )
        )
        result = self.execute_module(changed=True, failed=False)
        print(result)
        self.assertEqual(
            result["response"][0]["assign_credential"]["Assign Credentials"]["msg"],
            "Device Credential Assigned to a site is Successfully",
        )

    def test_device_credentials_workflow_manager_already_sync_cred(self):
        """
        Test case for device credential workflow manager when applying a device credential to site devices where sync is already applied.

        This test case checks the behavior of the device credential workflow manager when applying a device credential to site devices

        where sync is already applied in the specified Catalyst Center.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_version="2.3.7.6",
                catalystcenter_log=True,
                state="merged",
                config=self.playbook_config_apply,
            )
        )
        result = self.execute_module(changed=False, failed=False)
        print(result)
        self.assertEqual(
            result["response"][0]["apply_credential"]["No Apply Credentials"]["msg"],
            "No device available in the site",
        )

    def test_device_credentials_workflow_manager_update_verify(self):
        """
        Test case for device credential workflow manager when updating a device credential.

        This test case checks the behavior of the device credential workflow manager when updating a new device credentials in the specified Catalyst Center.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_version="2.3.5.3",
                catalystcenter_log=True,
                state="merged",
                config_verify=True,
                config=self.playbook_config_creation,
            )
        )
        result = self.execute_module(changed=True, failed=False)
        print(result)
        self.assertEqual(
            result["response"][0]["global_credential"]["Update"]["msg"],
            "Global Device Credential Updated Successfully",
        )

    def test_device_credentials_workflow_manager_apply_sync(self):
        """
        Test case for device credential workflow manager when applying a device credential to site devices.

        This test case checks the behavior of the device credential workflow manager when applying a device credential

        to site devices in the specified Catalyst Center.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_version="2.3.7.6",
                catalystcenter_log=True,
                state="merged",
                config=self.playbook_config_apply,
            )
        )
        result = self.execute_module(changed=False, failed=False)
        print(result["response"][0]["apply_credential"]["No Apply Credentials"]["msg"])
        self.assertEqual(
            result["response"][0]["apply_credential"]["No Apply Credentials"]["msg"],
            "No device available in the site",
        )

    def test_device_credentials_workflow_manager_invalid_state(self):
        """
        Test case for device credential workflow manager when state is invalid.

        This test case checks the behavior of the device credential workflow manager when state is invalid for the specified Catalyst Center.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_version="2.3.7.6",
                catalystcenter_log=True,
                state="merge",
                config=self.playbook_config_apply,
            )
        )
        result = self.execute_module(changed=False, failed=True)
        print(result)
        self.assertEqual(
            result["msg"], "value of state must be one of: merged, deleted, got: merge"
        )

    def test_device_credentials_workflow_manager_get_device_cred_exception(self):
        """
        Test case for device credential workflow manager when exception occured during sync credential.

        This test case checks the behavior of the device credential workflow manager, when exception
        occured during sync credential in the specified Catalyst Center.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_version="2.3.7.6",
                catalystcenter_log=True,
                state="merged",
                config=self.playbook_config_apply,
            )
        )
        result = self.execute_module(changed=False, failed=True)
        print(result["msg"])
        self.assertEqual(
            result["msg"],
            "Exception occurred while getting global device credentials: ",
        )

    def test_device_credentials_workflow_manager_invalid_site(self):
        """
        Test case for device credential workflow manager when provided site is invalid.

        This test case checks the behavior of the device credential workflow manager, when provided site is invalid in the specified Catalyst Center.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_version="2.3.7.6",
                catalystcenter_log=True,
                state="merged",
                config=self.playbook_config_assign,
            )
        )
        result = self.execute_module(changed=False, failed=True)
        print(result)
        self.assertIn(
            "An exception occurred while retrieving Site details for Site 'Global/Vietnam/halong/Hanoi'",
            result["msg"],
        )

    def test_device_credentials_workflow_manager_invalid_cli(self):
        """
        Test case for device credential workflow manager when provided cli is invalid.

        This test case checks the behavior of the device credential workflow manager when when provided cli is invalid in the specified Catalyst Center.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                catalystcenter_version="2.3.5.3",
                config=self.playbook_invalid_cli,
            )
        )
        result = self.execute_module(changed=False, failed=True)
        print(result)
        self.assertEqual(
            result["msg"],
            "Exception occurred while getting global device credentials: ",
        )

    def test_device_credentials_workflow_manager_invalid_site_response(self):
        """
        Test case for device credential workflow manager when provided site response is invalid.

        This test case checks the behavior of the device credential workflow manager when provided site response is invalid in the specified Catalyst Center.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                catalystcenter_version="2.3.5.3",
                config=self.playbook_config_apply,
            )
        )
        result = self.execute_module(changed=False, failed=True)
        print(result["msg"])
        self.assertTrue(
            result["msg"].startswith(
                "An exception occurred while retrieving Site details for Site 'Global/Vietnam/halong/Hanoi' does not exist in the Cisco Catalyst Center."
            )
        )

    def test_device_credentials_workflow_manager_invalid_site_response_2(self):
        """
        Test case for device credential workflow manager when provided site response is invalid.

        This test case checks the behavior of the device credential workflow manager when provided site response is invalid in the specified Catalyst Center.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                catalystcenter_version="2.3.5.3",
                config=self.playbook_config_apply,
            )
        )
        result = self.execute_module(changed=False, failed=True)
        print(result)
        self.assertEqual(
            result["msg"],
            "Exception occurred while getting global device credentials: ",
        )


def credential_manager():
    manager = device_credential_workflow_manager.DeviceCredential.__new__(
        device_credential_workflow_manager.DeviceCredential
    )
    manager.want = {}
    manager.result = {"response": [{"assign_credential": {}}]}
    manager.log = Mock()
    manager.pprint = Mock(side_effect=str)
    manager.check_return_status = Mock(return_value=manager)
    manager.get_ccc_version_as_integer = Mock(return_value=2379)
    manager.get_ccc_version_as_int_from_str = Mock(return_value=2353)
    manager.get_site_id = Mock(return_value=(True, "site-1"))
    manager.get_global_credentials_params = Mock(return_value={})
    return manager


def site_settings(cli_id):
    return {
        "cliCredentialsId": {
            "credentialsId": cli_id,
            "inheritedSiteName": "response metadata",
        },
        "snmpv2cReadCredentialsId": None,
        "snmpv2cWriteCredentialsId": {},
        "snmpv3CredentialsId": {"credentialsId": "snmp-3"},
        "httpReadCredentialsId": None,
        "httpWriteCredentialsId": {},
    }


def test_explicit_null_and_unset_are_kept_in_want():
    manager = credential_manager()
    manager.get_global_credentials_params = Mock(
        return_value={"cliCredential": [{"id": "cli-1"}]}
    )
    manager.get_want_assign_credentials(
        {
            "site_name": ["Global/USA/SAN JOSE"],
            "cli_credential": {"id": "cli-1"},
            "snmp_v3": None,
            "https_read": {},
        }
    )

    assert manager.want["assign_credentials"] == {
        "cliCredentialsId": {"credentialsId": "cli-1"},
        "snmpv3CredentialsId": None,
        "httpReadCredentialsId": {},
    }


def test_omitted_settings_preserve_the_sites_own_states():
    manager = credential_manager()
    manager.get_assigned_device_credential = Mock(return_value=site_settings("cli-1"))

    payload = manager.complete_site_credential_payload(
        "site-1", {"snmpv3CredentialsId": None, "httpReadCredentialsId": {}}
    )

    assert payload == {
        "cliCredentialsId": {"credentialsId": "cli-1"},
        "snmpv2cReadCredentialsId": None,
        "snmpv2cWriteCredentialsId": {},
        "snmpv3CredentialsId": None,
        "httpReadCredentialsId": {},
        "httpWriteCredentialsId": {},
    }
    manager.get_assigned_device_credential.assert_called_once_with(
        "site-1", inherited=False
    )


def test_each_site_gets_its_own_complete_put_payload():
    manager = credential_manager()
    manager.want = {
        "assign_credentials": {"snmpv3CredentialsId": None},
        "site_id": ["site-1", "site-2"],
    }
    manager.get_ccc_version = Mock(return_value="2.3.7.9")
    manager.compare_catalystcenter_versions = Mock(return_value=1)
    manager.get_site_id = Mock(return_value=(True, "global"))
    manager.get_assigned_device_credential = Mock(
        side_effect=[site_settings("cli-1"), site_settings("cli-2")]
    )
    manager.catalystcenter = Mock()
    manager.check_tasks_response_status = Mock(return_value=manager)

    manager.assign_credentials_to_site()

    calls = manager.catalystcenter._exec.call_args_list
    assert len(calls) == 2
    first = calls[0].kwargs["params"]
    second = calls[1].kwargs["params"]
    assert set(first) == {"id", "payload"}
    assert set(second) == {"id", "payload"}
    assert first["id"] == "site-1"
    assert second["id"] == "site-2"
    assert first["payload"]["cliCredentialsId"] == {"credentialsId": "cli-1"}
    assert second["payload"]["cliCredentialsId"] == {"credentialsId": "cli-2"}
    assert first["payload"]["snmpv3CredentialsId"] is None
    assert second["payload"]["snmpv3CredentialsId"] is None
    assert len(first["payload"]) == len(second["payload"]) == 6


def test_global_unset_preserves_other_global_settings():
    manager = credential_manager()
    manager.get_assigned_device_credential = Mock(
        return_value=site_settings("global-cli")
    )
    manager.catalystcenter = Mock()
    manager.check_tasks_response_status = Mock(return_value=manager)

    manager.assign_device_cred_to_global_site("global", {"snmpv3CredentialsId": {}}, {})

    payload = manager.catalystcenter._exec.call_args.kwargs["params"]
    assert set(payload) == {"id", "payload"}
    assert payload["id"] == "global"
    assert payload["payload"]["snmpv3CredentialsId"] == {}
    assert payload["payload"]["cliCredentialsId"] == {"credentialsId": "global-cli"}
    assert payload["payload"]["snmpv2cReadCredentialsId"] is None
    manager.get_assigned_device_credential.assert_called_once_with(
        "global", inherited=False
    )
