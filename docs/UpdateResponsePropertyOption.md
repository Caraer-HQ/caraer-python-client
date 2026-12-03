# UpdateResponsePropertyOption

Represents the response returned after a successful update operation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | [**PropertyOption**](PropertyOption.md) | The data payload of the response, if any. | [optional] 

## Example

```python
from caraer_client.models.update_response_property_option import UpdateResponsePropertyOption

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateResponsePropertyOption from a JSON string
update_response_property_option_instance = UpdateResponsePropertyOption.from_json(json)
# print the JSON string representation of the object
print(UpdateResponsePropertyOption.to_json())

# convert the object into a dict
update_response_property_option_dict = update_response_property_option_instance.to_dict()
# create an instance of UpdateResponsePropertyOption from a dict
update_response_property_option_from_dict = UpdateResponsePropertyOption.from_dict(update_response_property_option_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


