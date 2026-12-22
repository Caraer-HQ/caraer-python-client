# RelationColumn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_property** | **str** |  | [optional] 
**width** | **int** |  | [optional] 
**relation** | **str** |  | [optional] 
**calculation_function** | **str** |  | [optional] 
**calculation_result** | **object** |  | [optional] [readonly] 

## Example

```python
from caraer_client.models.relation_column import RelationColumn

# TODO update the JSON string below
json = "{}"
# create an instance of RelationColumn from a JSON string
relation_column_instance = RelationColumn.from_json(json)
# print the JSON string representation of the object
print(RelationColumn.to_json())

# convert the object into a dict
relation_column_dict = relation_column_instance.to_dict()
# create an instance of RelationColumn from a dict
relation_column_from_dict = RelationColumn.from_dict(relation_column_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


