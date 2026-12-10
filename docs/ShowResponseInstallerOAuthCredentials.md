# ShowResponseInstallerOAuthCredentials

Represents the response for viewing or showing a specific resource.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | [**InstallerOAuthCredentials**](InstallerOAuthCredentials.md) | The data payload of the response, if any. | [optional] 

## Example

```python
from caraer_client.models.show_response_installer_o_auth_credentials import ShowResponseInstallerOAuthCredentials

# TODO update the JSON string below
json = "{}"
# create an instance of ShowResponseInstallerOAuthCredentials from a JSON string
show_response_installer_o_auth_credentials_instance = ShowResponseInstallerOAuthCredentials.from_json(json)
# print the JSON string representation of the object
print(ShowResponseInstallerOAuthCredentials.to_json())

# convert the object into a dict
show_response_installer_o_auth_credentials_dict = show_response_installer_o_auth_credentials_instance.to_dict()
# create an instance of ShowResponseInstallerOAuthCredentials from a dict
show_response_installer_o_auth_credentials_from_dict = ShowResponseInstallerOAuthCredentials.from_dict(show_response_installer_o_auth_credentials_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


