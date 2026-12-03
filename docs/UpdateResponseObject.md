# UpdateResponseObject

Represents the response returned after a successful update operation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | **object** | The data payload of the response, if any. | [optional] 

## Example

```python
from caraer_client.models.update_response_object import UpdateResponseObject

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateResponseObject from a JSON string
update_response_object_instance = UpdateResponseObject.from_json(json)
# print the JSON string representation of the object
print(UpdateResponseObject.to_json())

# convert the object into a dict
update_response_object_dict = update_response_object_instance.to_dict()
# create an instance of UpdateResponseObject from a dict
update_response_object_from_dict = UpdateResponseObject.from_dict(update_response_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


