# ModuleAssetAccessRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ticket** | **str** |  | [optional] 
**origin** | **str** |  | [optional] 
**key** | **str** |  | [optional] 

## Example

```python
from caraer_client.models.module_asset_access_request import ModuleAssetAccessRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ModuleAssetAccessRequest from a JSON string
module_asset_access_request_instance = ModuleAssetAccessRequest.from_json(json)
# print the JSON string representation of the object
print(ModuleAssetAccessRequest.to_json())

# convert the object into a dict
module_asset_access_request_dict = module_asset_access_request_instance.to_dict()
# create an instance of ModuleAssetAccessRequest from a dict
module_asset_access_request_from_dict = ModuleAssetAccessRequest.from_dict(module_asset_access_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


