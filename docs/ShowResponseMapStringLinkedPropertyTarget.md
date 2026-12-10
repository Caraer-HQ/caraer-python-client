# ShowResponseMapStringLinkedPropertyTarget

Represents the response for viewing or showing a specific resource.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | [**Dict[str, LinkedPropertyTarget]**](LinkedPropertyTarget.md) | The data payload of the response, if any. | [optional] 

## Example

```python
from caraer_client.models.show_response_map_string_linked_property_target import ShowResponseMapStringLinkedPropertyTarget

# TODO update the JSON string below
json = "{}"
# create an instance of ShowResponseMapStringLinkedPropertyTarget from a JSON string
show_response_map_string_linked_property_target_instance = ShowResponseMapStringLinkedPropertyTarget.from_json(json)
# print the JSON string representation of the object
print(ShowResponseMapStringLinkedPropertyTarget.to_json())

# convert the object into a dict
show_response_map_string_linked_property_target_dict = show_response_map_string_linked_property_target_instance.to_dict()
# create an instance of ShowResponseMapStringLinkedPropertyTarget from a dict
show_response_map_string_linked_property_target_from_dict = ShowResponseMapStringLinkedPropertyTarget.from_dict(show_response_map_string_linked_property_target_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


