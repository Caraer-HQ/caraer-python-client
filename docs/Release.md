# Release


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**commit** | **str** |  | [optional] 
**version** | **str** |  | [optional] 
**notes** | **str** |  | [optional] 
**target** | **str** |  | [optional] 
**deploy** | **bool** |  | [optional] 
**prune** | **bool** |  | [optional] 
**publish_to_all** | **bool** |  | [optional] 
**retire_modules** | **List[str]** |  | [optional] 
**wait_for_runtime** | **bool** |  | [optional] 
**dry_run** | **bool** |  | [optional] 
**expected_catalog** | **str** |  | [optional] 
**expected_generation** | **str** |  | [optional] 

## Example

```python
from caraer_client.models.release import Release

# TODO update the JSON string below
json = "{}"
# create an instance of Release from a JSON string
release_instance = Release.from_json(json)
# print the JSON string representation of the object
print(Release.to_json())

# convert the object into a dict
release_dict = release_instance.to_dict()
# create an instance of Release from a dict
release_from_dict = Release.from_dict(release_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


