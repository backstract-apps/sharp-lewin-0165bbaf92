from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    student_id_number: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    student_id_number: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Courses(BaseModel):
    teacher_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    course_code: Optional[str]=None
    credits: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadCourses(BaseModel):
    teacher_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    course_code: Optional[str]=None
    credits: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Enrollments(BaseModel):
    profile_id: Optional[Union[int, float]]=None
    course_id: Optional[Union[int, float]]=None
    final_grade: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadEnrollments(BaseModel):
    profile_id: Optional[Union[int, float]]=None
    course_id: Optional[Union[int, float]]=None
    final_grade: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Attendance(BaseModel):
    profile_id: Optional[Union[int, float]]=None
    course_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadAttendance(BaseModel):
    profile_id: Optional[Union[int, float]]=None
    course_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostAttendance(BaseModel):
    profile_id: Optional[Union[int, float]]=None
    course_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAttendanceId(BaseModel):
    id: Union[int, float] = Field(...)
    profile_id: Optional[Union[int, float]]=None
    course_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCourses(BaseModel):
    teacher_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    course_code: Optional[str]=None
    credits: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCoursesId(BaseModel):
    id: Union[int, float] = Field(...)
    teacher_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    course_code: Optional[str]=None
    credits: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostEnrollments(BaseModel):
    profile_id: Optional[Union[int, float]]=None
    course_id: Optional[Union[int, float]]=None
    final_grade: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutEnrollmentsId(BaseModel):
    id: Union[int, float] = Field(...)
    profile_id: Optional[Union[int, float]]=None
    course_id: Optional[Union[int, float]]=None
    final_grade: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    student_id_number: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    student_id_number: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetAttendanceIdQueryParams(BaseModel):
    """Query parameter validation for get_attendance_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAttendanceIdQueryParams(BaseModel):
    """Query parameter validation for delete_attendance_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCoursesIdQueryParams(BaseModel):
    """Query parameter validation for get_courses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCoursesIdQueryParams(BaseModel):
    """Query parameter validation for delete_courses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEnrollmentsIdQueryParams(BaseModel):
    """Query parameter validation for get_enrollments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEnrollmentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_enrollments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
