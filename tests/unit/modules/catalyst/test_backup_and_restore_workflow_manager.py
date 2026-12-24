# Copyright (c) 2025 Cisco and/or its affiliates.

# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at

# http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

# Make coding more python3-ish

from __future__ import absolute_import, division, print_function

__metaclass__ = type

from unittest.mock import call, patch

from catalystcentersdk.exceptions import ApiError
from requests import Response

from ansible_collections.cisco.catalystcenter.plugins.modules import (
    backup_and_restore_workflow_manager,
)
from .catalystcenter_module import TestCatalystModule, set_module_args, loadPlaybookData


class TestCatalystCenterApplicationPolicyWorkflowManager(TestCatalystModule):

    module = backup_and_restore_workflow_manager
    test_data = loadPlaybookData("backup_and_restore_workflow_manager")

    playbook_create_schedule_backup = test_data.get("playbook_create_schedule_backup")
    playbook_nfs_config_alreadyexists = test_data.get(
        "playbook_nfs_config_alreadyexists"
    )
    playbook_nfs_config_delete = test_data.get("playbook_nfs_config_delete")
    playbook_create_nfs_config = test_data.get("playbook_create_nfs_config")
    playbook_backup_configuration_exception_dataretention_period = test_data.get(
        "playbook_backup_configuration_exception_dataretention_period"
    )
    playbook_negative_scenario1 = test_data.get("playbook_negative_scenario1")
    playbook_negative_scenario2 = test_data.get("playbook_negative_scenario2")
    playbook_negative_scenario3 = test_data.get("playbook_negative_scenario3")
    playbook_negative_scenario4 = test_data.get("playbook_negative_scenario4")
    playbook_negative_scenario6 = test_data.get("playbook_negative_scenario6")
    playbook_negative_scenario8 = test_data.get("playbook_negative_scenario8")
    playbook_negative_scenario9 = test_data.get("playbook_negative_scenario9")
    playbook_negative_scenario10 = test_data.get("playbook_negative_scenario10")
    playbook_negative_scenario12 = test_data.get("playbook_negative_scenario12")
    playbook_negative_scenario13 = test_data.get("playbook_negative_scenario13")
    playbook_negative_scenario14 = test_data.get("playbook_negative_scenario14")
    playbook_update_backup_config = test_data.get("playbook_update_backup_config")
    playbook_backup_config_alreadyexists1 = test_data.get(
        "playbook_backup_config_alreadyexists1"
    )
    playbook_backup_config_password_exception = test_data.get(
        "playbook_backup_config_password_exception"
    )
    playbook_restore_exception = test_data.get("playbook_restore_exception")
    playbook_backup_schedule_alreadydeleted1 = test_data.get(
        "playbook_backup_schedule_alreadydeleted1"
    )
    playbook_delete_backup_schedule = test_data.get("playbook_delete_backup_schedule")
    playbook_backup_schedule_alreadyexists = test_data.get(
        "playbook_backup_schedule_alreadyexists"
    )
    playbook_backup_retention_days = test_data.get("playbook_backup_retention_days")
    playbook_delete_all_backup = test_data.get("playbook_delete_all_backup")
    playbook_no_backup_todelete = test_data.get("playbook_no_backup_todelete")
    playbook_no_backup_todelete = test_data.get("playbook_no_backup_todelete")
    playbook_generate_new_backup = test_data.get("playbook_generate_new_backup")
    playbook_mountpath_notfound = test_data.get("playbook_mountpath_notfound")
    playbook_restore = test_data.get("playbook_restore")

    def setUp(self):
        super(TestCatalystCenterApplicationPolicyWorkflowManager, self).setUp()

        self.mock_catalystcenter_init = patch(
            "ansible_collections.cisco.catalystcenter.plugins.module_utils.catalystcenter.CatalystCenterSDK.__init__"
        )
        self.run_catalystcenter_init = self.mock_catalystcenter_init.start()
        self.run_catalystcenter_init.side_effect = [None]
        self.mock_catalystcenter_exec = patch(
            "ansible_collections.cisco.catalystcenter.plugins.module_utils.catalystcenter.CatalystCenterSDK._exec"
        )
        self.run_catalystcenter_exec = self.mock_catalystcenter_exec.start()

    def tearDown(self):
        super(TestCatalystCenterApplicationPolicyWorkflowManager, self).tearDown()
        self.mock_catalystcenter_exec.stop()
        self.mock_catalystcenter_init.stop()

    def load_fixtures(self, response=None, device=""):
        """
        Load fixtures for user.
        """
        if "playbook_create_schedule_backup" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_all_backup2"),
                self.test_data.get("create_backup1"),
                self.test_data.get("get_backup_and_restore_execution4"),
                self.test_data.get("get_backup_and_restore_execution5"),
                self.test_data.get("get_all_backup3"),
            ]

        elif "playbook_nfs_config_alreadyexists" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_all_n_f_s_configurations1"),
                self.test_data.get("get_all_n_f_s_configurations2"),
            ]

        elif "playbook_nfs_config_delete" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_all_n_f_s_configurations3"),
                self.test_data.get("get_all_n_f_s_configurations2"),
            ]

        elif "playbook_create_nfs_config" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_all_n_f_s_configurations8"),
                self.test_data.get("create_n_f_s_configuration"),
                self.test_data.get("get_all_n_f_s_configurations9"),
            ]

        elif (
            "playbook_backup_configuration_exception_dataretention_period"
            in self._testMethodName
        ):
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_backup_configuration5"),
                self.test_data.get("get_all_n_f_s_configurations7"),
            ]

        elif "playbook_negative_scenario1" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_all_backup6"),
            ]

        elif "playbook_negative_scenario3" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_all_backup7"),
            ]

        elif "playbook_negative_scenario4" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_all_n_f_s_configurations"),
            ]

        elif "playbook_negative_scenario8" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_all_backup8"),
            ]

        elif "playbook_negative_scenario9" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_all_n_f_s_configurations6"),
            ]

        elif "playbook_update_backup_config" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_all_n_f_s_configurations10"),
                self.test_data.get("get_backup_configuration"),
                self.test_data.get("get_all_n_f_s_configurations11"),
                self.test_data.get("get_all_n_f_s_configurations12"),
                self.test_data.get("create_backup_configuration"),
                self.test_data.get("get_all_n_f_s_configurations31"),
                self.test_data.get("get_backup_configuration7"),
            ]

        elif "playbook_backup_config_alreadyexists1" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_all_n_f_s_configurations13"),
                self.test_data.get("get_backup_configuration8"),
                self.test_data.get("get_all_n_f_s_configurations14"),
                self.test_data.get("get_all_n_f_s_configurations15"),
                self.test_data.get("get_all_n_f_s_configurations32"),
                self.test_data.get("get_backup_configuration9"),
            ]

        elif "playbook_backup_config_password_exception" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_all_n_f_s_configurations16"),
                self.test_data.get("get_backup_configuration10"),
                self.test_data.get("get_all_n_f_s_configurations17"),
            ]

        elif "playbook_restore_exception" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_all_n_f_s_configurations21"),
                self.test_data.get("get_all_backup"),
            ]

        elif "playbook_backup_schedule_alreadydeleted1" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_all_n_f_s_configurations24"),
                self.test_data.get("get_all_backup12"),
                self.test_data.get("get_all_n_f_s_configurations25"),
                self.test_data.get("get_all_backup13"),
            ]

        elif "playbook_delete_backup_schedule" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_all_n_f_s_configurations26"),
                self.test_data.get("get_all_backup14"),
                self.test_data.get("delete_backup"),
                self.test_data.get("get_backup_and_restore_execution"),
                self.test_data.get("get_backup_and_restore_execution1"),
                self.test_data.get("get_all_n_f_s_configurations27"),
                self.test_data.get("get_all_backup15"),
            ]

        elif "playbook_backup_schedule_alreadyexists" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_all_n_f_s_configurations28"),
                self.test_data.get("get_all_backup16"),
                self.test_data.get("get_all_n_f_s_configurations29"),
                self.test_data.get("get_all_backup17"),
            ]

        elif "playbook_backup_retention_days" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_all_n_f_s_configurations33"),
                self.test_data.get("get_all_backup33"),
                self.test_data.get("delete_backup30"),
                self.test_data.get("get_backup_and_restore_execution50"),
                self.test_data.get("get_backup_and_restore_execution51"),
                self.test_data.get("get_all_n_f_s_configurations34"),
                self.test_data.get("get_all_backup34"),
            ]

        elif "playbook_delete_all_backup" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_all_n_f_s_configurations35"),
                self.test_data.get("get_all_backup35"),
                self.test_data.get("delete_backup35"),
                self.test_data.get("get_backup_and_restore_execution35"),
                self.test_data.get("get_backup_and_restore_execution36"),
                self.test_data.get("get_all_n_f_s_configurations36"),
                self.test_data.get("get_all_backup36"),
            ]

        elif "playbook_no_backup_todelete" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_all_n_f_s_configurations37"),
                self.test_data.get("get_all_backup37"),
                self.test_data.get("get_all_n_f_s_configurations38"),
                self.test_data.get("get_all_backup38"),
            ]

        elif "playbook_generate_new_backup" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_all_n_f_s_configurations39"),
                self.test_data.get("get_all_backup39"),
                self.test_data.get("create_backup"),
                self.test_data.get("get_backup_and_restore_execution39"),
                self.test_data.get("get_backup_and_restore_execution40"),
            ]

        elif "playbook_generate_new_backup" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_all_n_f_s_configurations39"),
                self.test_data.get("get_all_backup39"),
                self.test_data.get("create_backup"),
                self.test_data.get("get_backup_and_restore_execution39"),
                self.test_data.get("get_backup_and_restore_execution40"),
            ]

        elif "playbook_restore" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("get_all_n_f_s_configurations50"),
                self.test_data.get("get_all_backup50"),
                self.test_data.get("restore_backup"),
                self.test_data.get("get_backup_and_restore_execution60"),
                self.test_data.get("get_backup_and_restore_execution61"),
            ]

    def test_backup_and_restore_workflow_manager_playbook_create_schedule_backup(self):
        """
        Test case for creating a scheduled backup in Cisco Catalyst Center.
        Verifies that the workflow manager correctly creates and schedules
        a backup when the specified configuration is applied.
        """

        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_create_schedule_backup,
            )
        )
        result = self.execute_module(changed=True, failed=False)
        print(result)
        self.assertEqual(
            result.get("response"),
            "Backup(s) 'BACKUP24_07' created successfully in Cisco Catalyst Center.",
        )

    def test_backup_and_restore_workflow_manager_playbook_nfs_config_alreadyexists(
        self,
    ):
        """
        Test case for handling an already existing NFS configuration in Cisco Catalyst Center.
        Verifies that the workflow manager does not reconfigure NFS and correctly
        returns a message indicating that the configuration already exists.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_nfs_config_alreadyexists,
            )
        )
        result = self.execute_module(changed=False, failed=False)
        print(result)
        self.assertEqual(
            result.get("response"),
            "NFS Configuration(s) '/home/nfsshare/backups/TB19' already exist in Cisco Catalyst Center.",
        )

    def test_backup_and_restore_workflow_manager_playbook_nfs_config_delete(self):
        """
        Test case for deleting an existing NFS configuration in Cisco Catalyst Center.
        Verifies that the workflow manager correctly removes the specified configuration
        and returns the expected success message upon deletion.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="deleted",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_nfs_config_delete,
            )
        )
        result = self.execute_module(changed=True, failed=False)
        print(result)
        self.assertEqual(
            result.get("response"),
            "NFS Configuration(s) '/home/nfsshare/backups/TB19' deleted successfully from Cisco Catalyst Center.",
        )

    def test_backup_and_restore_workflow_manager_playbook_create_nfs_config(self):
        """
        Test case for creating an NFS configuration in Cisco Catalyst Center.
        Verifies that the workflow manager successfully creates the NFS configuration
        when the specified parameters are applied.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_create_nfs_config,
            )
        )
        result = self.execute_module(changed=True, failed=False)
        print(result)
        self.assertEqual(
            result.get("response"),
            "NFS Configuration(s) '/home/nfsshare/backups/TB22' created successfully in Cisco Catalyst Center.",
        )

    def test_backup_and_restore_workflow_manager_playbook_backup_configuration_exception_dataretention_period(
        self,
    ):
        """
        Test case for handling invalid data retention period in backup configuration.
        Verifies that the workflow manager raises an error when the retention period
        exceeds the allowed maximum.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_backup_configuration_exception_dataretention_period,
            )
        )
        result = self.execute_module(changed=False, failed=True)
        print(result)
        self.assertEqual(
            result.get("response"),
            "Configuration validation failed with invalid parameters: ['data_retention_period: 61 : The item exceeds the allowed range of min: 3 and max: 60']",
        )

    def test_backup_and_restore_workflow_manager_playbook_negative_scenario1(self):
        """
        Negative test case for missing required fields in backup schedule.
        Verifies that the workflow manager raises an error when 'name' and 'scope'
        are not provided.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_negative_scenario1,
            )
        )
        result = self.execute_module(changed=False, failed=True)
        print(result)
        self.assertEqual(
            result.get("response"),
            "Mandatory fields 'name', 'scope' must be specified for backup.",
        )

    def test_backup_and_restore_workflow_manager_playbook_negative_scenario2(self):
        """
        Negative test case for unsupported Cisco Catalyst Center version.
        Verifies that the workflow manager raises an error when the version does not
        support the Backup and Restore feature.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                config_verify=True,
                catalystcenter_version="2.3.7.6",
                config=self.playbook_negative_scenario2,
            )
        )
        result = self.execute_module(changed=False, failed=True)
        print(result)
        self.assertEqual(
            result.get("msg"),
            "The specified version '2.3.7.6' does not support the 'Backup and restore' feature. Supported version(s) start from '3.1.3.0' onwards.",
        )

    def test_backup_and_restore_workflow_manager_playbook_negative_scenario3(self):
        """
        Negative test case for restoring a non-existent backup.
        Verifies that the workflow manager raises an error when the specified backup
        name does not exist in Cisco Catalyst Center.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_negative_scenario3,
            )
        )
        result = self.execute_module(changed=False, failed=True)
        print(result)
        self.assertEqual(
            result.get("response"), "No backup found with the name 'BACKUP25_07'."
        )

    def test_backup_and_restore_workflow_manager_playbook_negative_scenario4(self):
        """
        Negative test case for missing fields in NFS configuration.
        Verifies that the workflow manager raises an error when 'server_ip' or
        'source_path' is not specified.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_negative_scenario4,
            )
        )
        result = self.execute_module(changed=False, failed=True)
        print(result)
        self.assertEqual(
            result.get("response"),
            "Configuration validation failed with invalid parameters: ['source_path : Required parameter not found']",
        )

    def test_backup_and_restore_workflow_manager_playbook_negative_scenario6(self):
        """
        Negative test case for missing fields in restore configuration.
        Verifies that the workflow manager raises an error when 'name' or
        'encryption_passphrase' is not specified for restore.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_negative_scenario6,
            )
        )
        result = self.execute_module(changed=False, failed=True)
        print(result)
        self.assertEqual(
            result.get("response"),
            "Configuration validation failed with invalid parameters: ['encryption_passphrase : Required parameter not found']",
        )

    def test_backup_and_restore_workflow_manager_playbook_negative_scenario8(self):
        """
        Negative test case for deleting a backup schedule without specifying 'name'.
        Verifies that the workflow manager raises an error when 'name' is missing
        in the delete request.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="deleted",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_negative_scenario8,
            )
        )
        result = self.execute_module(changed=False, failed=True)
        print(result)
        self.assertEqual(
            result.get("response"),
            "Either set 'delete_all_backup: true' or provide a 'name' for deletion.",
        )

    def test_backup_and_restore_workflow_manager_playbook_negative_scenario9(self):
        """
        Negative test case for deleting an NFS configuration without required fields.
        Verifies that the workflow manager raises an error when 'server_ip' or
        'source_path' is missing in the delete request.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="deleted",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_negative_scenario9,
            )
        )
        result = self.execute_module(changed=False, failed=True)
        print(result)
        self.assertEqual(
            result.get("response"),
            "Configuration validation failed with invalid parameters: ['source_path : Required parameter not found']",
        )

    def test_backup_and_restore_workflow_manager_playbook_negative_scenario10(self):
        """
        Negative test case for invalid backup name format.
        Verifies that the workflow manager raises an error when the backup name does
        not meet the required naming rules.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_negative_scenario10,
            )
        )
        result = self.execute_module(changed=False, failed=True)
        print(result)
        self.assertEqual(
            result.get("response"),
            "Backup name must begin with an alphabet and can contain letters, digits, and the following special characters: @, #, _, -, and space.",
        )

    def test_backup_and_restore_workflow_manager_playbook_negative_scenario12(self):
        """
        Negative test case for missing configuration in playbook.
        Verifies that the workflow manager raises an error when none of
        'backup_configuration', 'nfs_configuration', 'backup_schedule',
        or 'restore_details' is provided.
        """

        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_negative_scenario12,
            )
        )
        result = self.execute_module(changed=False, failed=True)
        print(result)
        self.assertEqual(
            result.get("response"),
            "Backup and restore workflow requires at least one configuration section: "
            "'backup_storage_configuration', 'nfs_configuration', 'backup', or 'restore_operations'",
        )

    def test_backup_and_restore_workflow_manager_playbook_negative_scenario13(self):
        """
        Negative test case for invalid parameter type in backup configuration.
        Verifies that the workflow manager raises an error when a dict is provided
        instead of the expected list.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_negative_scenario13,
            )
        )
        result = self.execute_module(changed=False, failed=True)

        print(result)
        self.maxDiff = None
        self.assertEqual(
            result.get("response"),
            "Configuration validation failed with invalid parameters: "
            "[\"'backup_storage_configuration': '{'data_retention_period': 53, 'encryption_passphrase': "
            "'<encryption_passphrase>', 'nfs_details': {'nfs_port': 2049, 'nfs_portmapper_port': 111, "
            "'nfs_version': 'nfs4', 'server_ip': '172.27.17.90', 'source_path': "
            "'/home/nfsshare/backups/TB19'}, 'server_type': 'NFS'}' is invalid. "
            "Reason: expected type: 'list'. Provided type: 'dict'. \"]",
        )

    def test_backup_and_restore_workflow_manager_playbook_update_backup_config(self):
        """
        Test case for updating backup configuration in Cisco Catalyst Center.
        Verifies that the workflow manager correctly updates the configuration
        when the specified parameters are applied.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_update_backup_config,
            )
        )
        result = self.execute_module(changed=True, failed=False)

        print(result)
        self.assertEqual(
            result.get("response"),
            "Backup Configuration(s) '/home/nfsshare/backups/TB18' updated successfully in Cisco Catalyst Center.",
        )

    def test_backup_and_restore_workflow_manager_playbook_backup_config_alreadyexists1(
        self,
    ):
        """
        Test case for handling already existing backup configuration.
        Verifies that the workflow manager detects existing configurations and
        avoids reconfiguring them unnecessarily.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_backup_config_alreadyexists1,
            )
        )
        result = self.execute_module(changed=False, failed=False)

        print(result)
        self.assertEqual(
            result.get("response"),
            "Backup Configuration(s) '/home/nfsshare/backups/TB18' already exist in Cisco Catalyst Center.",
        )

    def test_backup_and_restore_workflow_manager_playbook_backup_config_password_exception(
        self,
    ):
        """
        Negative test case for backup configuration update failure due to password issue.
        Verifies that the workflow manager raises an error when updating backup
        configuration fails because of an invalid or missing encryption passphrase.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_backup_config_password_exception,
            )
        )
        result = self.execute_module(changed=False, failed=True)
        print(result)
        self.assertEqual(
            result.get("response"),
            "An error occurred while retrieving all NFS configuration details: ",
        )

    def test_backup_and_restore_workflow_manager_playbook_negative_scenario14(self):
        """
        Negative test case for missing restore parameters.
        Verifies that the workflow manager raises an error when both 'name' and
        'encryption_passphrase' are not specified for restore.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_negative_scenario14,
            )
        )
        result = self.execute_module(changed=False, failed=True)
        print(result)
        self.assertEqual(
            result.get("response"),
            "Invalid fields ['names'] found in 'restore_operations'. Allowed fields: ['encryption_passphrase', 'name', 'restore_task_timeout']",
        )

    def test_backup_and_restore_workflow_manager_playbook_restore_exception(self):
        """
        Negative test case for restore operation failure.
        Verifies that the workflow manager raises an error when restoring a backup
        fails unexpectedly.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_restore_exception,
            )
        )
        result = self.execute_module(changed=False, failed=True)
        print(result)
        self.assertEqual(
            result.get("response"), "An error occurred while restoring backup: "
        )

    def test_backup_and_restore_workflow_manager_playbook_backup_schedule_alreadydeleted1(
        self,
    ):
        """
        Test case for handling already deleted backup schedule.
        Verifies that the workflow manager correctly identifies that a backup schedule
        is not present and confirms deletion.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="deleted",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_backup_schedule_alreadydeleted1,
            )
        )
        result = self.execute_module(changed=False, failed=False)
        print(result)
        self.assertEqual(
            result.get("response"),
            "Backup with name 'BACKUP25_07' does not exist in the Cisco Catalyst Center or has already been deleted.",
        )

    def test_backup_and_restore_workflow_manager_playbook_delete_backup_schedule(self):
        """
        Test case for deleting a backup schedule in Cisco Catalyst Center.
        Verifies that the workflow manager successfully deletes the backup schedule
        when the specified configuration is applied.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="deleted",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_delete_backup_schedule,
            )
        )
        result = self.execute_module(changed=True, failed=False)
        print(result)
        self.assertEqual(
            result.get("response"),
            "Backup(s) 'BACKUP24_07' deleted successfully from Cisco Catalyst Center.",
        )

    def test_backup_and_restore_workflow_manager_playbook_backup_schedule_alreadyexists(
        self,
    ):
        """
        Test case for handling already existing backup schedule.
        Verifies that the workflow manager correctly identifies the presence of an
        existing backup schedule and confirms that no changes are needed.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_backup_schedule_alreadyexists,
            )
        )
        result = self.execute_module(changed=False, failed=False)
        print(result)
        self.assertEqual(result.get("response"), "Backup 'BACKUP24_07' already exists.")

    def test_backup_and_restore_workflow_manager_playbook_backup_retention_days(self):
        """
        Test case for handling backup deletion with timestamp.
        Verifies that the workflow manager correctly identifies the backup to delete
        based on the provided timestamp.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="deleted",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_backup_retention_days,
            )
        )
        result = self.execute_module(changed=True, failed=False)
        print(result)
        self.assertEqual(
            result.get("response"),
            "Backup(s) 'BACKUP_Without_Assurance' deleted successfully from Cisco Catalyst Center.",
        )

    def test_backup_and_restore_workflow_manager_playbook_delete_all_backup(self):
        """
        Test case for handling deletion of all backups.
        Verifies that the workflow manager correctly identifies and deletes all backups.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="deleted",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_delete_all_backup,
            )
        )
        result = self.execute_module(changed=True, failed=False)
        print(result)
        self.assertEqual(
            result.get("response"),
            "All Backup(s) 'BACKUP03_10_20251003_165205' deleted successfully from Cisco Catalyst Center.",
        )

    def test_backup_and_restore_workflow_manager_playbook_no_backup_todelete(self):
        """
        Test case for handling no backup to delete scenario.
        Verifies that the workflow manager correctly identifies when there are no backups to delete.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="deleted",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_no_backup_todelete,
            )
        )
        result = self.execute_module(changed=False, failed=False)
        print(result)
        self.assertEqual(
            result.get("response"),
            "No backup available in Cisco Catalyst Center to delete.",
        )

    def test_backup_and_restore_workflow_manager_playbook_generate_new_backup(self):
        """
        Test case for handling no backup to delete scenario.
        Verifies that the workflow manager correctly identifies when there are no backups to delete.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_generate_new_backup,
            )
        )
        result = self.execute_module(changed=False, failed=True)
        print(result)
        self.assertEqual(
            result.get("response"),
            "An error occurred while creating backup: "
            "{'msg': \"Creation of backup 'BACKUP05_10' failed\", "
            "'response': \"Creation of backup 'BACKUP05_10' failed\", 'failed': True}",
        )

    def test_backup_and_restore_workflow_manager_playbook_restore(self):
        """
        Test case for successful backup restoration operation in Cisco Catalyst Center.
        Verifies that the workflow manager correctly restores backup 'BACKUP29_09' with proper encryption passphrase.
        """
        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=True,
                state="merged",
                config_verify=True,
                catalystcenter_version="3.1.3.0",
                config=self.playbook_restore,
            )
        )
        result = self.execute_module(changed=True, failed=False)
        print(result)
        self.assertEqual(
            result.get("response"),
            "Backup(s) 'BACKUP29_09' restored successfully in Cisco Catalyst Center.",
        )

    def _mock_physical_disk_backup(self, current_config, storage_response, wrapped=False):
        self.run_catalystcenter_init.side_effect = [None]
        self.run_catalystcenter_exec.reset_mock()

        def mock_sdk(*, family, function, params=None, op_modifies=False):
            nonlocal current_config
            self.assertEqual(family, "backup")
            if function == "get_backup_configuration":
                return {"response": current_config} if wrapped else current_config
            if function == "get_backup_storages":
                self.assertFalse(op_modifies)
                self.assertEqual(params, {"storage_type": "PHYSICAL_DISK"})
                if isinstance(storage_response, Exception):
                    raise storage_response
                return storage_response
            if function == "create_backup_configuration":
                self.assertTrue(op_modifies)
                current_config = params["payload"].copy()
                current_config.pop("encryptionPassphrase", None)
                return {"response": {"message": "Backup configuration updated"}}
            self.fail(f"Unexpected Catalyst Center API call {function}")

        self.run_catalystcenter_exec.side_effect = mock_sdk
        set_module_args(
            dict(
                catalystcenter_host="192.0.2.100",
                catalystcenter_username="<username>",
                catalystcenter_password="<password>",
                catalystcenter_version="3.1.6.0",
                config_verify=True,
                state="merged",
                config=[{
                    "backup_storage_configuration": [{
                        "server_type": "PHYSICAL_DISK",
                        "data_retention_period": 3,
                        "encryption_passphrase": "<Backup_Passphrase_1>",
                    }],
                }],
            )
        )

    def test_creates_and_updates_physical_disk_backup_without_nfs(self):
        mount_path = "/mnt/backup-disk"
        current_configurations = (
            ("create", {}),
            ("switch from NFS", {"type": "NFS", "mountPath": "/mnt/nfs", "dataRetention": 5}),
            (
                "update physical retention",
                {"type": "PHYSICAL_DISK", "mountPath": mount_path, "dataRetention": 5},
            ),
        )
        for operation, current_config in current_configurations:
            with self.subTest(operation=operation):
                self._mock_physical_disk_backup(
                    current_config,
                    {"response": [{"mountPoint": mount_path}]},
                    wrapped=operation == "switch from NFS",
                )

                self.execute_module(changed=True)

                writes = [
                    api_call for api_call in self.run_catalystcenter_exec.call_args_list
                    if api_call.kwargs.get("op_modifies")
                ]
                self.assertEqual(writes, [call(
                    family="backup",
                    function="create_backup_configuration",
                    op_modifies=True,
                    params={"payload": {
                        "type": "PHYSICAL_DISK",
                        "mountPath": mount_path,
                        "dataRetention": 3,
                        "encryptionPassphrase": "<Backup_Passphrase_1>",
                    }},
                )])

    def test_keeps_matching_physical_disk_backup_configuration(self):
        mount_path = "/mnt/backup-disk"
        self._mock_physical_disk_backup(
            {
                "type": "PHYSICAL_DISK",
                "mountPath": mount_path,
                "dataRetention": 3,
                "isEncryptionPassPhraseAvailable": True,
            },
            {"response": [{"mountPoint": "/mnt/another-backup-disk"}, {"mountPoint": mount_path}]},
        )

        self.execute_module(changed=False)

        self.assertFalse(any(
            api_call.kwargs.get("op_modifies")
            for api_call in self.run_catalystcenter_exec.call_args_list
        ))

    def test_rejects_physical_disk_backup_without_an_unambiguous_mount(self):
        mount_responses = (
            ("missing", [], r"no .*mount"),
            ("invalid", [{"mountPoint": ""}], r"no .*mount"),
            (
                "ambiguous",
                [{"mountPoint": "/mnt/disk-a"}, {"mountPoint": "/mnt/disk-b"}],
                r"multiple|ambiguous",
            ),
        )
        for case, disks, expected_detail in mount_responses:
            with self.subTest(mount_case=case):
                self._mock_physical_disk_backup({}, {"response": disks})

                result = self.execute_module(failed=True)

                self.assertIn("physical-disk", result["msg"].lower())
                self.assertIn("mount", result["msg"].lower())
                self.assertRegex(result["msg"].lower(), expected_detail)
                self.assertFalse(any(
                    api_call.kwargs.get("op_modifies")
                    for api_call in self.run_catalystcenter_exec.call_args_list
                ))

    def test_reports_unsupported_physical_disk_backup_storage(self):
        raw_error_detail = "Raw controller response details."
        unsupported_error = RuntimeError(
            "status_code: 400, Physical disk backup is not supported on this deployment. "
            f"{raw_error_detail}"
        )
        self._mock_physical_disk_backup({}, unsupported_error)

        result = self.execute_module(failed=True)

        self.assertIn("physical-disk", result["msg"].lower())
        self.assertRegex(result["msg"].lower(), r"unsupported|not supported")
        self.assertNotIn(raw_error_detail, str(result))
        self.assertFalse(any(
            api_call.kwargs.get("op_modifies")
            for api_call in self.run_catalystcenter_exec.call_args_list
        ))

    def test_reports_nfs_backup_http_failures_without_controller_details(self):
        raw_details = "Synthetic controller response: <Backup_Passphrase_1>"
        response = Response()
        response.status_code = 403
        cases = (
            ("read", {}, "get_backup_configuration", "current backup configuration"),
            ("create", {}, "create_backup_configuration", "creating NFS backup configuration"),
            (
                "update",
                {"type": "NFS", "mountPath": "/mnt/backup", "dataRetention": 5},
                "create_backup_configuration",
                "updating NFS backup configuration",
            ),
        )

        for action, current_config, failing_function, expected_message in cases:
            with self.subTest(action=action):
                def mock_sdk(*, function, **_kwargs):
                    if function == failing_function:
                        raise RuntimeError(raw_details) from ApiError(response)
                    if function == "get_backup_configuration":
                        return current_config
                    if function == "get_all_n_f_s_configurations":
                        return {"response": [{
                            "spec": {"server": "192.0.2.111", "sourcePath": "/exports/backup"},
                            "status": {"destinationPath": "/mnt/backup"},
                        }]}
                    self.fail(f"Unexpected Catalyst Center API call {function}")

                self.run_catalystcenter_init.side_effect = [None]
                self.run_catalystcenter_exec.side_effect = mock_sdk
                set_module_args({
                    "catalystcenter_host": "192.0.2.100",
                    "catalystcenter_username": "<username>",
                    "catalystcenter_password": "<password>",
                    "catalystcenter_version": "3.1.6.0",
                    "config": [{"backup_storage_configuration": [{
                        "server_type": "NFS",
                        "nfs_details": {
                            "server_ip": "192.0.2.111",
                            "source_path": "/exports/backup",
                        },
                        "data_retention_period": 3,
                        "encryption_passphrase": "<Backup_Passphrase_1>",
                    }]}],
                })

                with (
                    patch.object(self.module.BackupRestore, "log") as mock_log,
                    patch.object(self.module.time, "sleep", return_value=None),
                ):
                    result = self.execute_module(failed=True)

                self.assertIn(expected_message, result["msg"])
                self.assertIn("HTTP 403", result["msg"])
                self.assertNotIn(raw_details, str(result))
                self.assertNotIn(raw_details, str(mock_log.call_args_list))
