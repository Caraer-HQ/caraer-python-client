# Routing


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**on_slug_change** | [**SlugChange**](SlugChange.md) |  | [optional] 
**on_unpublish** | [**Unpublish**](Unpublish.md) |  | [optional] 

## Example

```python
from caraer_client.models.routing import Routing

# TODO update the JSON string below
json = "{}"
# create an instance of Routing from a JSON string
routing_instance = Routing.from_json(json)
# print the JSON string representation of the object
print(Routing.to_json())

# convert the object into a dict
routing_dict = routing_instance.to_dict()
# create an instance of Routing from a dict
routing_from_dict = Routing.from_dict(routing_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


