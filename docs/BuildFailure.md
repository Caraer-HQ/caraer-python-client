# BuildFailure


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**step** | **str** |  | [optional] 
**message** | **str** |  | [optional] 
**file** | **str** |  | [optional] 
**import_path** | **str** |  | [optional] 

## Example

```python
from caraer_client.models.build_failure import BuildFailure

# TODO update the JSON string below
json = "{}"
# create an instance of BuildFailure from a JSON string
build_failure_instance = BuildFailure.from_json(json)
# print the JSON string representation of the object
print(BuildFailure.to_json())

# convert the object into a dict
build_failure_dict = build_failure_instance.to_dict()
# create an instance of BuildFailure from a dict
build_failure_from_dict = BuildFailure.from_dict(build_failure_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


