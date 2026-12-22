# AppSettingFieldSchema


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**label** | **str** |  | [optional] 
**type** | **str** |  | [optional] 
**required** | **bool** |  | [optional] 
**help_text** | **str** |  | [optional] 
**related_display** | **str** |  | [optional] 
**text** | **str** |  | [optional] 
**paragraph** | **str** |  | [optional] 
**options** | [**List[SettingOption]**](SettingOption.md) |  | [optional] 
**options_source** | [**AppSettingOptionsSource**](AppSettingOptionsSource.md) |  | [optional] 
**action_source** | [**AppSettingActionSource**](AppSettingActionSource.md) |  | [optional] 
**content_source** | [**AppSettingContentSource**](AppSettingContentSource.md) |  | [optional] 
**refresh_interval_seconds** | **int** |  | [optional] 
**default_value** | **object** |  | [optional] 
**hidden** | **bool** |  | [optional] 
**advanced** | **bool** |  | [optional] 
**group** | **str** |  | [optional] 
**tab** | **str** |  | [optional] 
**fields** | [**List[AppSettingFieldSchema]**](AppSettingFieldSchema.md) |  | [optional] 
**filter_traits** | **List[str]** |  | [optional] 
**filter_object** | **str** |  | [optional] 
**visible_when** | [**List[AppSettingCondition]**](AppSettingCondition.md) |  | [optional] 
**item_fields** | [**List[AppSettingFieldSchema]**](AppSettingFieldSchema.md) |  | [optional] 
**min** | **int** |  | [optional] 
**max** | **int** |  | [optional] 
**item_label** | **str** |  | [optional] 
**value** | **object** |  | [optional] 
**has_value** | **bool** |  | [optional] 
**clear_value** | **bool** |  | [optional] 
**mapping_value** | [**AppSettingFieldMappingStructure**](AppSettingFieldMappingStructure.md) |  | [optional] 
**value_scope** | **str** |  | [optional] 
**action** | **bool** |  | [optional] 
**settings_group** | **bool** |  | [optional] 
**filter_property_types** | **List[str]** |  | [optional] 
**filter_property_formats** | **List[str]** |  | [optional] 

## Example

```python
from caraer_client.models.app_setting_field_schema import AppSettingFieldSchema

# TODO update the JSON string below
json = "{}"
# create an instance of AppSettingFieldSchema from a JSON string
app_setting_field_schema_instance = AppSettingFieldSchema.from_json(json)
# print the JSON string representation of the object
print(AppSettingFieldSchema.to_json())

# convert the object into a dict
app_setting_field_schema_dict = app_setting_field_schema_instance.to_dict()
# create an instance of AppSettingFieldSchema from a dict
app_setting_field_schema_from_dict = AppSettingFieldSchema.from_dict(app_setting_field_schema_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


