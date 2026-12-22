# DirectionChange


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object_uuid** | **str** |  | [optional] 
**expected** | **str** |  | [optional] 
**direction** | **str** |  | [optional] 

## Example

```python
from caraer_client.models.direction_change import DirectionChange

# TODO update the JSON string below
json = "{}"
# create an instance of DirectionChange from a JSON string
direction_change_instance = DirectionChange.from_json(json)
# print the JSON string representation of the object
print(DirectionChange.to_json())

# convert the object into a dict
direction_change_dict = direction_change_instance.to_dict()
# create an instance of DirectionChange from a dict
direction_change_from_dict = DirectionChange.from_dict(direction_change_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


