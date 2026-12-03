# Adoption


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**repository** | **str** |  | [optional] 
**branch** | **str** |  | [optional] 
**path** | **str** |  | [optional] 
**commit** | **str** |  | [optional] 
**expected_head** | **str** |  | [optional] 
**expected_catalog** | **str** |  | [optional] 
**expected_build** | **str** |  | [optional] 
**apply** | **bool** |  | [optional] 
**accept_project_differences** | **bool** |  | [optional] 

## Example

```python
from caraer_client.models.adoption import Adoption

# TODO update the JSON string below
json = "{}"
# create an instance of Adoption from a JSON string
adoption_instance = Adoption.from_json(json)
# print the JSON string representation of the object
print(Adoption.to_json())

# convert the object into a dict
adoption_dict = adoption_instance.to_dict()
# create an instance of Adoption from a dict
adoption_from_dict = Adoption.from_dict(adoption_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


