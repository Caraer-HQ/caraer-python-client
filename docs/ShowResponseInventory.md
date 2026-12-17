# ShowResponseInventory

Represents the response for viewing or showing a specific resource.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | [**Inventory**](Inventory.md) | The data payload of the response, if any. | [optional] 

## Example

```python
from caraer_client.models.show_response_inventory import ShowResponseInventory

# TODO update the JSON string below
json = "{}"
# create an instance of ShowResponseInventory from a JSON string
show_response_inventory_instance = ShowResponseInventory.from_json(json)
# print the JSON string representation of the object
print(ShowResponseInventory.to_json())

# convert the object into a dict
show_response_inventory_dict = show_response_inventory_instance.to_dict()
# create an instance of ShowResponseInventory from a dict
show_response_inventory_from_dict = ShowResponseInventory.from_dict(show_response_inventory_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


