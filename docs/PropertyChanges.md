# PropertyChanges


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**add** | **List[str]** |  | [optional] 
**remove** | **List[str]** |  | [optional] 

## Example

```python
from caraer_client.models.property_changes import PropertyChanges

# TODO update the JSON string below
json = "{}"
# create an instance of PropertyChanges from a JSON string
property_changes_instance = PropertyChanges.from_json(json)
# print the JSON string representation of the object
print(PropertyChanges.to_json())

# convert the object into a dict
property_changes_dict = property_changes_instance.to_dict()
# create an instance of PropertyChanges from a dict
property_changes_from_dict = PropertyChanges.from_dict(property_changes_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


