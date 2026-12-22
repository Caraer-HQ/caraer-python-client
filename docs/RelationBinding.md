# RelationBinding


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**relation_uuid** | **str** |  | [optional] 
**object_uuid** | **str** |  | [optional] 
**property_uuid** | **str** |  | [optional] 
**prefer_primary** | **bool** |  | [optional] 
**sort_property** | **str** |  | [optional] 
**sort_direction** | **str** |  | [optional] 
**sort_on_relation** | **bool** |  | [optional] 

## Example

```python
from caraer_client.models.relation_binding import RelationBinding

# TODO update the JSON string below
json = "{}"
# create an instance of RelationBinding from a JSON string
relation_binding_instance = RelationBinding.from_json(json)
# print the JSON string representation of the object
print(RelationBinding.to_json())

# convert the object into a dict
relation_binding_dict = relation_binding_instance.to_dict()
# create an instance of RelationBinding from a dict
relation_binding_from_dict = RelationBinding.from_dict(relation_binding_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


