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

# Make coding more python3-ish
from __future__ import absolute_import, division, print_function

__metaclass__ = type
from unittest.mock import call, patch
from ansible_collections.cisco.catalystcenter.plugins.modules import (
    network_compliance_workflow_manager,
)
from .catalystcenter_module import TestCatalystModule, set_module_args, loadPlaybookData


class TestNetworkCompliance(TestCatalystModule):

    module = network_compliance_workflow_manager

    test_data = loadPlaybookData("network_compliance_workflow_manager_intent")

    def setUp(self):
        super(TestNetworkCompliance, self).setUp()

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

        print(f"Mock for CatalystCenterSDK._exec: {self.run_catalystcenter_exec}")

    def tearDown(self):
        super(TestNetworkCompliance, self).tearDown()
        self.mock_catalystcenter_init.stop()
        self.mock_catalystcenter_exec.stop()

    def load_fixtures(self, response=None, device=""):
        print("Inside load_fixtures")
        # FIXTURE FOR SUCCESS TESTCASES ############################################################

        # Run full compliance using an IP Address list
        if "run_compliance_with_iplist" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("response_get_device_list"),
                self.test_data.get("response_compliance_details_of_device"),
                self.test_data.get("response_get_task_id_success"),
                self.test_data.get("response_get_task_status_by_id"),
                self.test_data.get("response_get_compliance_details_of_device_2"),
            ]

        # Run full compliance using site
        if "run_compliance_with_site" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("reponse_get_sites"),
                self.test_data.get("response_get_assigned_network_devices"),
                self.test_data.get("response_get_device_by_id"),
                self.test_data.get("response_get_device_by_id_2"),
                self.test_data.get("response_get_compliance_details_of_device_3"),
                self.test_data.get("response_get_task_id_success"),
                self.test_data.get("response_get_task_status_by_id"),
                self.test_data.get("response_get_compliance_details_of_device_4"),
            ]

        # Run full compliance using an IP Address list and specific categories
        if "run_compliance_with_categories" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("response_get_device_list_2"),
                self.test_data.get("response_get_compliance_details_of_device_5"),
                self.test_data.get("response_get_compliance_details_of_device_6"),
                self.test_data.get("response_get_compliance_details_of_device_7"),
                self.test_data.get("response_get_compliance_details_of_device_8"),
                self.test_data.get("response_get_compliance_details_of_device_9"),
                self.test_data.get("response_get_compliance_details_of_device_10"),
                self.test_data.get("response_get_compliance_details_of_device_11"),
                self.test_data.get("response_get_compliance_details_of_device_12"),
                self.test_data.get("response_get_compliance_details_of_device_13"),
                self.test_data.get("response_get_compliance_details_of_device_14"),
                self.test_data.get("response_get_compliance_details_of_device_15"),
                self.test_data.get("response_get_compliance_details_of_device_16"),
                self.test_data.get("response_get_compliance_details_of_device_17"),
                self.test_data.get("response_get_compliance_details_of_device_18"),
                self.test_data.get("response_get_compliance_details_of_device_19"),
                self.test_data.get("response_get_compliance_details_of_device_20"),
                self.test_data.get("response_get_task_id_success"),
                self.test_data.get("response_get_task_status_by_id"),
                self.test_data.get("response_get_compliance_details_of_device_5"),
                self.test_data.get("response_get_compliance_details_of_device_6"),
                self.test_data.get("response_get_compliance_details_of_device_7"),
                self.test_data.get("response_get_compliance_details_of_device_8"),
                self.test_data.get("response_get_compliance_details_of_device_9"),
                self.test_data.get("response_get_compliance_details_of_device_10"),
                self.test_data.get("response_get_compliance_details_of_device_11"),
                self.test_data.get("response_get_compliance_details_of_device_12"),
                self.test_data.get("response_get_compliance_details_of_device_13"),
                self.test_data.get("response_get_compliance_details_of_device_14"),
                self.test_data.get("response_get_compliance_details_of_device_15"),
                self.test_data.get("response_get_compliance_details_of_device_16"),
                self.test_data.get("response_get_compliance_details_of_device_17"),
                self.test_data.get("response_get_compliance_details_of_device_18"),
                self.test_data.get("response_get_compliance_details_of_device_19"),
                self.test_data.get("response_get_compliance_details_of_device_20"),
            ]

        # Run full compliance using site with categories
        if "run_compliance_with_site_categories" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("reponse_get_sites"),
                self.test_data.get("response_get_assigned_network_devices"),
                self.test_data.get("response_get_device_by_id"),
                self.test_data.get("response_get_device_by_id_2"),
                self.test_data.get("response_get_compliance_details_of_device_17"),
                self.test_data.get("response_get_compliance_details_of_device_18"),
                self.test_data.get("response_get_compliance_details_of_device_19"),
                self.test_data.get("response_get_compliance_details_of_device_20"),
                self.test_data.get("response_get_task_id_success"),
                self.test_data.get("response_get_task_status_by_id"),
                self.test_data.get("response_get_compliance_details_of_device_17"),
                self.test_data.get("response_get_compliance_details_of_device_18"),
                self.test_data.get("response_get_compliance_details_of_device_19"),
                self.test_data.get("response_get_compliance_details_of_device_20"),
            ]

        # Run Sync Device Config
        if "run_sync_device_config" in self._testMethodName:
            self.run_catalystcenter_exec.side_effect = [
                self.test_data.get("response_get_device_list"),
                self.test_data.get("response_compliance_details_sync_device_config"),
                self.test_data.get(
                    "response_get_compliance_details_sync_device_config_2"
                ),
                self.test_data.get("response_get_task_id_success"),
                self.test_data.get("response_get_task_status_by_id"),
                self.test_data.get(
                    "response_get_compliance_details_sync_device_config_3"
                ),
                self.test_data.get("response_get_task_id_success"),
                self.test_data.get("response_get_task_status_by_id"),
                self.test_data.get(
                    "response_get_compliance_details_sync_device_config_4"
                ),
            ]

    # SUCCESS TESTCASES ########################################################################################

    # Run full compliance using an IP Address list
    def test_run_compliance_with_iplist(self):
        print(
            "Test Data: {test_data}".format(
                test_data=self.test_data.get("playbook_config_run_compliance_iplist")
            )
        )

        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=False,
                catalystcenter_log_level="DEBUG",
                catalystcenter_version="2.3.7.9",
                config_verify=True,
                catalystcenter_log_append=False,
                state="merged",
                config=self.test_data.get("playbook_config_run_compliance_iplist"),
            )
        )
        result = self.execute_module(changed=True, failed=False)
        self.assertIn(
            "Run Compliance Check Succeeded for following device(s)", result.get("msg")
        )

    # Run full compliance using site name
    def test_run_compliance_with_site(self):
        print(
            "Test Data: {test_data}".format(
                test_data=self.test_data.get("playbook_config_run_compliance_site")
            )
        )

        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=False,
                catalystcenter_log_level="DEBUG",
                catalystcenter_version="2.3.7.9",
                config_verify=True,
                catalystcenter_log_append=False,
                state="merged",
                config=self.test_data.get("playbook_config_run_compliance_site"),
            )
        )
        result = self.execute_module(changed=True, failed=False)
        self.assertIn(
            "Run Compliance Check Succeeded for following device(s)", result.get("msg")
        )

    # Run full compliance using categories
    def test_run_compliance_with_categories(self):
        print(
            "Test Data: {test_data}".format(
                test_data=self.test_data.get(
                    "playbook_config_run_compliance_with_categories"
                )
            )
        )

        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=False,
                catalystcenter_log_level="DEBUG",
                catalystcenter_version="2.3.7.9",
                config_verify=True,
                catalystcenter_log_append=False,
                state="merged",
                config=self.test_data.get(
                    "playbook_config_run_compliance_with_categories"
                ),
            )
        )
        result = self.execute_module(changed=True, failed=False)
        self.assertIn(
            "Run Compliance Check Succeeded for following device(s)", result.get("msg")
        )

    # Run full compliance using categories
    def test_run_compliance_with_site_categories(self):
        print(
            "Test Data: {test_data}".format(
                test_data=self.test_data.get(
                    "playbook_config_run_compliance_with_site_categories"
                )
            )
        )

        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=False,
                catalystcenter_log_level="DEBUG",
                catalystcenter_version="2.3.7.9",
                config_verify=True,
                catalystcenter_log_append=False,
                state="merged",
                config=self.test_data.get(
                    "playbook_config_run_compliance_with_site_categories"
                ),
            )
        )
        result = self.execute_module(changed=True, failed=False)
        self.assertIn(
            "Run Compliance Check Succeeded for following device(s)", result.get("msg")
        )

    # Run sync device config
    def test_run_sync_device_config(self):
        print(
            "Test Data: {test_data}".format(
                test_data=self.test_data.get("playbook_config_sync_device_config")
            )
        )

        set_module_args(
            dict(
                catalystcenter_host="1.1.1.1",
                catalystcenter_username="dummy",
                catalystcenter_password="dummy",
                catalystcenter_log=False,
                catalystcenter_log_level="DEBUG",
                catalystcenter_version="2.3.7.9",
                config_verify=True,
                catalystcenter_log_append=False,
                state="merged",
                config=self.test_data.get("playbook_config_sync_device_config"),
            )
        )
        result = self.execute_module(changed=True, failed=False)
        self.assertIn(
            "Sync Device Configuration Succeeded for following device(s)",
            result.get("msg"),
        )

    def test_rejects_nonpositive_compliance_batch_size_before_processing(self):
        valid_config = dict(
            ip_address_list=["192.0.2.10"],
            run_compliance=True,
            run_compliance_categories=["RUNNING_CONFIG"],
            sync_device_config=False,
            run_compliance_batch_size=1,
        )
        for invalid_batch_size in (0, -1):
            with self.subTest(batch_size=invalid_batch_size):
                self.run_catalystcenter_init.side_effect = [None]
                invalid_config = dict(valid_config, run_compliance_batch_size=invalid_batch_size)
                set_module_args(
                    dict(
                        catalystcenter_host="192.0.2.100",
                        catalystcenter_username="<username>",
                        catalystcenter_password="<password>",
                        catalystcenter_version="2.3.7.9",
                        config=[valid_config, invalid_config],
                    )
                )
                self.run_catalystcenter_exec.reset_mock()

                result = self.execute_module(failed=True)

                self.run_catalystcenter_exec.assert_not_called()
                self.assertIn("run_compliance_batch_size must be at least 1", result["msg"])
                self.assertFalse(result.get("changed", False))

    def test_run_compliance_at_minimum_and_default_batch_sizes(self):
        device_response = self.test_data["response_get_device_list"]
        device = device_response["response"][0]
        workflow = self.module.NetworkCompliance
        expected_write = call(
            family="compliance",
            function="run_compliance",
            op_modifies=True,
            params=dict(
                deviceUuids=[device["id"]],
                triggerFull=False,
                categories=["RUNNING_CONFIG"],
            ),
        )
        batch_size_cases = [({"run_compliance_batch_size": 1}, 1), ({}, 100)]
        for batch_options, expected_batch_size in batch_size_cases:
            with self.subTest(batch_options=batch_options):
                self.run_catalystcenter_init.side_effect = [None]
                self.run_catalystcenter_exec.reset_mock()
                self.run_catalystcenter_exec.side_effect = [
                    device_response,
                    self.test_data["response_compliance_details_of_device"],
                    self.test_data["response_get_task_id_success"],
                    self.test_data["response_get_task_status_by_id"],
                    self.test_data["response_get_compliance_details_of_device_2"],
                ]
                config = dict(
                    ip_address_list=[device["managementIpAddress"]],
                    run_compliance=True,
                    run_compliance_categories=["RUNNING_CONFIG"],
                    sync_device_config=False,
                    **batch_options,
                )
                set_module_args(
                    dict(
                        catalystcenter_host="192.0.2.100",
                        catalystcenter_username="<username>",
                        catalystcenter_password="<password>",
                        catalystcenter_version="2.3.7.9",
                        config=[config],
                    )
                )

                with patch.object(
                    workflow, "run_compliance", autospec=True, side_effect=workflow.run_compliance
                ) as run_compliance:
                    result = self.execute_module(changed=True)

                self.assertEqual(result["status"], "success")
                self.assertEqual(run_compliance.call_args.kwargs["batch_size"], expected_batch_size)
                write_calls = [
                    api_call
                    for api_call in self.run_catalystcenter_exec.call_args_list
                    if api_call.kwargs.get("op_modifies")
                ]
                self.assertEqual(write_calls, [expected_write])

    def _configure_combined_selectors(self, requested_ips, child_site_ips, unreachable_ips=()):
        site_name = "Global/USA/New York"
        site_id = "00000000-0000-4000-8000-000000000100"
        child_site_id = "00000000-0000-4000-8000-000000000101"
        child_site_name = f"{site_name}/NY_BLD1"
        sites_by_query = {
            site_name: [{"id": site_id, "nameHierarchy": site_name, "type": "area"}],
            f"{site_name}/.*": [
                {"id": child_site_id, "nameHierarchy": child_site_name, "type": "building"}
            ],
        }
        assigned_ips_by_site = {site_id: [], child_site_id: child_site_ips}
        devices_by_ip = {}
        for idx, ip in enumerate(dict.fromkeys(requested_ips + child_site_ips), start=1):
            device_id = f"00000000-0000-4000-8000-{idx:012d}"
            devices_by_ip[ip] = {
                "managementIpAddress": ip,
                "id": device_id,
                "instanceUuid": device_id,
                "family": "Switches and Hubs",
                "reachabilityStatus": "Unreachable" if ip in unreachable_ips else "Reachable",
                "collectionStatus": "Managed",
            }
        devices_by_id = {device["id"]: device for device in devices_by_ip.values()}

        def mock_sdk(*, function, params, **kwargs):
            if function == "get_device_list":
                return {"response": [devices_by_ip[ip] for ip in params["management_ip_address"]]}
            if function == "get_sites":
                return {"response": sites_by_query[params["name_hierarchy"]]}
            if function == "get_site_assigned_network_devices":
                site_ips = assigned_ips_by_site[params["site_id"]]
                return {"response": [{"deviceId": devices_by_ip[ip]["id"]} for ip in site_ips]}
            if function == "get_device_by_id":
                return {"response": devices_by_id[params["id"]]}
            if function == "compliance_details_of_device":
                return {"response": [{
                    "deviceUuid": params["device_uuid"],
                    "complianceType": "RUNNING_CONFIG",
                    "status": "COMPLIANT",
                }]}
            if function == "run_compliance":
                return self.test_data["response_get_task_id_success"]
            if function == "get_tasks_by_id":
                return self.test_data["response_get_task_status_by_id"]
            self.fail(f"Unexpected Catalyst Center API call {function}")

        self.run_catalystcenter_init.side_effect = [None]
        self.run_catalystcenter_exec.reset_mock()
        self.run_catalystcenter_exec.side_effect = mock_sdk
        set_module_args(
            dict(
                catalystcenter_host="192.0.2.100",
                catalystcenter_username="<username>",
                catalystcenter_password="<password>",
                catalystcenter_version="2.3.7.9",
                config=[dict(
                    ip_address_list=requested_ips,
                    site_name=site_name,
                    run_compliance=True,
                    run_compliance_categories=["RUNNING_CONFIG"],
                    sync_device_config=False,
                )],
            )
        )
        return devices_by_ip

    def test_audits_only_listed_devices_in_a_child_site(self):
        matching_ip = "192.0.2.4"
        unreachable_ip = "192.0.2.6"
        devices_by_ip = self._configure_combined_selectors(
            [matching_ip, "192.0.2.1"],
            [matching_ip, "192.0.2.5", unreachable_ip],
            unreachable_ips=[unreachable_ip],
        )

        result = self.execute_module(changed=True)

        writes = [
            api_call for api_call in self.run_catalystcenter_exec.call_args_list
            if api_call.kwargs.get("op_modifies")
        ]
        self.assertEqual(writes, [call(
            family="compliance",
            function="run_compliance",
            op_modifies=True,
            params=dict(
                deviceUuids=[devices_by_ip[matching_ip]["id"]],
                triggerFull=False,
                categories=["RUNNING_CONFIG"],
            ),
        )])
        summary = result["msg"]["Run Compliance Check Succeeded for following device(s)"]
        self.assertEqual(summary["Total Devices Checked"], 1)
        self.assertEqual(list(result["response"]), [matching_ip])
        self.assertNotIn("Run Compliance Check Skipped for following device(s)", result["msg"])

    def test_disjoint_or_empty_site_lookup_does_not_run_compliance(self):
        for child_site_ips in (["192.0.2.4"], []):
            with self.subTest(child_site_ips=child_site_ips):
                self._configure_combined_selectors(["192.0.2.1"], child_site_ips)

                result = self.execute_module(failed=True)

                self.assertIn("No eligible devices match both", result["msg"])
                self.assertFalse(result.get("changed", False))
                self.assertFalse(any(
                    api_call.kwargs.get("family") == "compliance"
                    for api_call in self.run_catalystcenter_exec.call_args_list
                ))

    def test_skips_each_config_entry_without_actions(self):
        first_ip, later_ip = "192.0.2.1", "192.0.2.2"
        device_ids = {
            first_ip: "00000000-0000-4000-8000-000000000001",
            later_ip: "00000000-0000-4000-8000-000000000002",
        }
        no_action = dict(
            ip_address_list=["192.0.2.4"],
            run_compliance=False,
            sync_device_config=False,
        )
        first_audit = dict(
            ip_address_list=[first_ip],
            run_compliance=True,
            run_compliance_categories=["RUNNING_CONFIG"],
            sync_device_config=False,
        )
        later_audit = dict(first_audit, ip_address_list=[later_ip])
        no_action_with_empty_categories = dict(
            no_action, ip_address_list=["192.0.2.5"], run_compliance_categories=[]
        )
        cases = (
            ("before", [no_action, first_audit], [first_ip]),
            ("between", [first_audit, no_action, later_audit], [first_ip, later_ip]),
            ("after", [first_audit, no_action], [first_ip]),
            ("all", [no_action, no_action_with_empty_categories], []),
        )

        def mock_sdk(*, function, params, **kwargs):
            if function == "get_device_list":
                return {"response": [
                    {
                        "managementIpAddress": ip,
                        "id": device_ids[ip],
                        "family": "Switches and Hubs",
                        "reachabilityStatus": "Reachable",
                        "collectionStatus": "Managed",
                    }
                    for ip in params["management_ip_address"]
                ]}
            if function == "compliance_details_of_device":
                return {"response": [{
                    "deviceUuid": params["device_uuid"],
                    "complianceType": "RUNNING_CONFIG",
                    "status": "COMPLIANT",
                }]}
            if function == "run_compliance":
                return self.test_data["response_get_task_id_success"]
            if function == "get_tasks_by_id":
                return self.test_data["response_get_task_status_by_id"]
            self.fail(f"Unexpected Catalyst Center API call {function}")

        for no_action_position, config, expected_ips in cases:
            with self.subTest(no_action_position=no_action_position):
                self.run_catalystcenter_init.side_effect = [None]
                self.run_catalystcenter_exec.reset_mock()
                self.run_catalystcenter_exec.side_effect = mock_sdk
                set_module_args(
                    dict(
                        catalystcenter_host="192.0.2.100",
                        catalystcenter_username="<username>",
                        catalystcenter_password="<password>",
                        catalystcenter_version="2.3.7.9",
                        config=config,
                    )
                )

                result = self.execute_module(changed=bool(expected_ips))

                if expected_ips:
                    write_targets = [
                        api_call.kwargs["params"]["deviceUuids"]
                        for api_call in self.run_catalystcenter_exec.call_args_list
                        if api_call.kwargs.get("op_modifies")
                    ]
                    self.assertEqual(write_targets, [[device_ids[ip]] for ip in expected_ips])
                    self.assertEqual(result["status"], "success")
                    self.assertIn(expected_ips[-1], result["response"])
                else:
                    self.run_catalystcenter_exec.assert_not_called()
                    self.assertEqual(result["status"], "ok")
                    self.assertTrue(result["msg"].startswith("No actions were requested."))
