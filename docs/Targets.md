# Targets


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**pages** | [**List[Target]**](Target.md) |  | [optional] 
**total** | **int** |  | [optional] 

## Example

```python
from caraer_client.models.targets import Targets

# TODO update the JSON string below
json = "{}"
# create an instance of Targets from a JSON string
targets_instance = Targets.from_json(json)
# print the JSON string representation of the object
print(Targets.to_json())

# convert the object into a dict
targets_dict = targets_instance.to_dict()
# create an instance of Targets from a dict
targets_from_dict = Targets.from_dict(targets_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


