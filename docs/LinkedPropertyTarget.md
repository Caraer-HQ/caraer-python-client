# LinkedPropertyTarget


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** |  | [optional] 
**object_name** | **str** |  | [optional] 
**property_name** | **str** |  | [optional] 
**record_uuid** | **str** |  | [optional] 
**value** | **object** |  | [optional] 
**relation_name** | **str** |  | [optional] 

## Example

```python
from caraer_client.models.linked_property_target import LinkedPropertyTarget

# TODO update the JSON string below
json = "{}"
# create an instance of LinkedPropertyTarget from a JSON string
linked_property_target_instance = LinkedPropertyTarget.from_json(json)
# print the JSON string representation of the object
print(LinkedPropertyTarget.to_json())

# convert the object into a dict
linked_property_target_dict = linked_property_target_instance.to_dict()
# create an instance of LinkedPropertyTarget from a dict
linked_property_target_from_dict = LinkedPropertyTarget.from_dict(linked_property_target_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


