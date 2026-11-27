/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_lstmap.c                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: moboulah <marvin@42.fr>                    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/16 10:27:42 by moboulah          #+#    #+#             */
/*   Updated: 2026/10/16 10:27:43 by moboulah         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "libft.h"

t_list	*ft_lstmap(t_list *lst, void *(*f)(void *), void (*del)(void *))
{
	t_list	*lst2;
	t_list	*temp;
	t_list	*new;
	void	*new_content;

	if (!lst || !f || !del)
		return (NULL);
	lst2 = NULL;
	temp = lst;
	while (temp)
	{
		new_content = f(temp->content);
		new = ft_lstnew(new_content);
		if (!new)
		{
			del(new_content);
			ft_lstclear(&lst2, del);
			return (NULL);
		}
		ft_lstadd_back(&lst2, new);
		temp = temp->next;
	}
	return (lst2);
}


// void	del(void *content)
// {
// 	free(content);
// }

// void	*f(void *content)
// {
// 	int	*a = content;

// 	*a += 1;

// 	return (content);
// }

// #include <stdio.h>

// int main(void)
// {
// 	int arr[4] = {1, 2, 3, 4};
// 	int	i = 0;
// 	t_list	*head = NULL;
// 	t_list	*lst = NULL;

// 	while(i < 4)
// 	{
// 		ft_lstadd_front(&head, ft_lstnew(&arr[i]));
// 		printf("[%d]", *(int *)head->content);
// 		i++;
// 	}

// 	printf("\n");

// 	lst = ft_lstmap(head, f, del);
// 	while (lst)
// 	{
// 		printf("[%d]", *(int *)lst->content);
// 		lst = lst->next;
// 	}
// 	return 0;
// }
