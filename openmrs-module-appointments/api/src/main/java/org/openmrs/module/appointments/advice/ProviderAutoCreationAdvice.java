package org.openmrs.module.appointments.advice;

import org.springframework.aop.MethodBeforeAdvice;
import org.springframework.aop.AfterReturningAdvice;
import org.openmrs.module.appointments.helper.ProviderAutoCreateHelper;

import java.lang.reflect.Method;

public class ProviderAutoCreationAdvice implements MethodBeforeAdvice, AfterReturningAdvice {

    @Override
    public void before(Method method, Object[] args, Object target) throws Throwable {
        String methodName = method.getName();
        if (methodName.startsWith("get") || methodName.startsWith("search") || methodName.startsWith("all")) {
            ProviderAutoCreateHelper.syncUsersToProviders(false);
        }
    }

    @Override
    public void afterReturning(Object returnValue, Method method, Object[] args, Object target) throws Throwable {
        String methodName = method.getName();
        if (methodName.startsWith("save") || methodName.startsWith("create") || methodName.startsWith("update")) {
            ProviderAutoCreateHelper.syncUsersToProviders(true);
        }
    }
}
