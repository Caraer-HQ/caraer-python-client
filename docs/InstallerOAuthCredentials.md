# InstallerOAuthCredentials


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**client_secret** | **str** |  | [optional] 

## Example

```python
from caraer_client.models.installer_o_auth_credentials import InstallerOAuthCredentials

# TODO update the JSON string below
json = "{}"
# create an instance of InstallerOAuthCredentials from a JSON string
installer_o_auth_credentials_instance = InstallerOAuthCredentials.from_json(json)
# print the JSON string representation of the object
print(InstallerOAuthCredentials.to_json())

# convert the object into a dict
installer_o_auth_credentials_dict = installer_o_auth_credentials_instance.to_dict()
# create an instance of InstallerOAuthCredentials from a dict
installer_o_auth_credentials_from_dict = InstallerOAuthCredentials.from_dict(installer_o_auth_credentials_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


