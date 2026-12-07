# Names


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**firstname** | **str** |  | 
**lastname** | **str** |  | 

## Example

```python
from caraer_client.models.names import Names

# TODO update the JSON string below
json = "{}"
# create an instance of Names from a JSON string
names_instance = Names.from_json(json)
# print the JSON string representation of the object
print(Names.to_json())

# convert the object into a dict
names_dict = names_instance.to_dict()
# create an instance of Names from a dict
names_from_dict = Names.from_dict(names_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


