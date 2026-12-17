# Bulk


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sources** | **List[str]** |  | [optional] 
**enabled** | **bool** |  | [optional] 

## Example

```python
from caraer_client.models.bulk import Bulk

# TODO update the JSON string below
json = "{}"
# create an instance of Bulk from a JSON string
bulk_instance = Bulk.from_json(json)
# print the JSON string representation of the object
print(Bulk.to_json())

# convert the object into a dict
bulk_dict = bulk_instance.to_dict()
# create an instance of Bulk from a dict
bulk_from_dict = Bulk.from_dict(bulk_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


